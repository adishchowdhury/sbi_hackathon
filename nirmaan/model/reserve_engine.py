#!/usr/bin/env python3
"""
Nirmaan 2.0 - reference contribution / reserve engine + synthetic stress model.

SYNTHETIC ONLY. No real money, no worker data, not an actuarial or pricing model.
All premiums, rates, caps and income processes are ILLUSTRATIVE parameters taken from the
03 blueprint or invented here to stress the mechanism. Results are "what must be true"
diagnostics, not evidence about real workers.

Units: money is stored as integer PAISE (1 INR = 100 paise) to avoid float drift.

Usage:
  python3 reserve_engine.py test         # edge-case tests (hand-computed expectations)
  python3 reserve_engine.py montecarlo   # synthetic cohort stress table + CSV
  python3 reserve_engine.py fixture      # synthetic event-log fixture CSV
  python3 reserve_engine.py all
"""
from __future__ import annotations
import csv
import os
import random
import sys
from dataclasses import dataclass, replace

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")


def inr(x: float) -> int:
    return int(round(x * 100))


def fmt(p: int) -> str:
    return f"{p / 100:,.2f}"


# --------------------------------------------------------------------------- parameters
@dataclass(frozen=True)
class Params:
    premium: int = inr(100)        # P: monthly premium due (illustrative, NOT a quote)
    rate_bp: int = 100             # r in basis points; 100 bp = 1.00 % of eligible settled payout
    cap: int = inr(200)            # C: max allocation per cap window
    cap_window: int = 1            # months per cap window (1 = monthly cap)
    target_mult: float = 3.0       # B* = target_mult x P
    seed_reserve: int = 0          # reserve funded at enrolment (worker top-up / sponsor); 0 = blueprint

    @property
    def target(self) -> int:
        return int(round(self.target_mult * self.premium))


# --------------------------------------------------------------------------- ledger
class Ledger:
    """Separates bank-confirmed earmarked funds from pending (allocated, unconfirmed) funds.

    Contribution rule (blueprint p.5):   d = max(0, min(r*payout, remaining_cap, target_shortfall))
    Pending funds count against cap and target (atomic reservation) but NOT toward paying premiums.
    """

    def __init__(self, p: Params):
        self.p = p
        self.confirmed = p.seed_reserve
        self.pending = 0
        self.alloc: dict[int, int] = {}      # cap window -> paise allocated and not released
        self.events: dict[str, dict] = {}    # idempotency: event id -> record

    # -- contribution ---------------------------------------------------------------
    def payout_event(self, eid: str, amount: int, month: int, consent=True, paused=False):
        if eid in self.events:                       # idempotency on settled-payout id
            return 0, "DUPLICATE_IGNORED"
        w = (month - 1) // self.p.cap_window
        if not consent:
            self.events[eid] = dict(d=0, w=w, state="NO_CONSENT")
            return 0, "NO_CONSENT"
        if paused:
            self.events[eid] = dict(d=0, w=w, state="PAUSED")
            return 0, "PAUSED"
        rate_amt = amount * self.p.rate_bp // 10000
        remaining_cap = max(0, self.p.cap - self.alloc.get(w, 0))
        shortfall = max(0, self.p.target - self.confirmed - self.pending)
        d = max(0, min(rate_amt, remaining_cap, shortfall))
        if d == 0:
            why = "RATE_ZERO" if rate_amt == 0 else ("CAP_REACHED" if remaining_cap == 0 else "TARGET_MET")
        elif d == rate_amt:
            why = "RATE_BINDING"
        elif d == remaining_cap:
            why = "CAP_BINDING"
        else:
            why = "TARGET_BINDING"
        self.pending += d
        self.alloc[w] = self.alloc.get(w, 0) + d
        self.events[eid] = dict(d=d, w=w, state="ALLOCATED")
        return d, why

    def settle(self, eid: str):
        e = self.events[eid]
        if e["state"] == "ALLOCATED":
            self.pending -= e["d"]
            self.confirmed += e["d"]
            e["state"] = "SETTLED"

    def fail(self, eid: str):
        """Bank transfer failed: release pending money AND the cap headroom it consumed."""
        e = self.events[eid]
        if e["state"] == "ALLOCATED":
            self.pending -= e["d"]
            self.alloc[e["w"]] -= e["d"]
            e["state"] = "FAILED_RELEASED"

    def reverse_payout(self, eid: str):
        """Platform reverses the payout. Design choice (documented): if the contribution is still
        pending, cancel it; if already bank-confirmed, it is the worker's own earmarked money and
        stays in the reserve (withdrawable) - we do not claw it back and do not free cap headroom."""
        e = self.events[eid]
        if e["state"] == "ALLOCATED":
            self.fail(eid)
            e["state"] = "REVERSED_CANCELLED"
        elif e["state"] == "SETTLED":
            e["state"] = "REVERSED_KEPT"

    def withdraw(self, amount: int) -> int:
        taken = min(amount, self.confirmed)
        self.confirmed -= taken
        return taken

    # -- premium ---------------------------------------------------------------------
    def premium_due(self) -> bool:
        """Pay from BANK-CONFIRMED funds only. Pending funds never count."""
        if self.confirmed >= self.p.premium:
            self.confirmed -= self.p.premium
            return True
        return False


# --------------------------------------------------------------------------- policy run
def run_policy(payouts, p: Params, withdrawals=None, paused_months=(), keep_modelling_after_gap=True):
    """Monthly model. Month 1: first premium paid separately by the worker (not from reserve).
    From month 2: premium due at month START from bank-confirmed reserve; contribution at month END.
    No grace is assumed (stress assumption, NOT a contractual claim). Once a due is unfunded the policy
    is treated as LAPSED_UNREVIVED (absorbing): cover cannot be restored by collecting money - the
    insurer must confirm revival or issue a new policy; no backdating."""
    L = Ledger(p)
    rows, status, first_gap = [], "IN_FORCE", None
    withdrawals = withdrawals or {}
    for m, pay in enumerate(payouts, start=1):
        due_from_reserve = 0
        if m >= 2 and status == "IN_FORCE":
            if L.premium_due():
                due_from_reserve = p.premium
            else:
                status, first_gap = "UNFUNDED_DUE", m
        elif status in ("UNFUNDED_DUE", "LAPSED_UNREVIVED") and m > (first_gap or 0):
            status = "LAPSED_UNREVIVED"
        d = 0
        why = ""
        if pay is not None:
            d, why = L.payout_event(f"E{m}", int(pay), m, paused=(m in paused_months))
            L.settle(f"E{m}")
        if m in withdrawals:
            L.withdraw(withdrawals[m])
        rows.append(dict(month=m, payout=int(pay or 0), due_funded=due_from_reserve,
                         contribution=d, closing_reserve=L.confirmed, status=status, why=why))
        if first_gap and not keep_modelling_after_gap:
            break
    return rows, first_gap


# --------------------------------------------------------------------------- tests
def tests():
    ok = 0

    def check(name, cond, detail=""):
        nonlocal ok
        if not cond:
            raise AssertionError(f"FAIL: {name} {detail}")
        ok += 1
        print(f"  PASS  {name}")

    # T1 - reproduce the blueprint's 7-month table (p.7) exactly
    pays = [inr(x) for x in (20000, 15000, 20000, 0, 0, 0, 0)]
    rows, gap = run_policy(pays, Params())
    exp_contrib = [200, 150, 150, 0, 0, 0, 0]
    exp_reserve = [200, 250, 300, 200, 100, 0, 0]
    exp_status = ["IN_FORCE"] * 6 + ["UNFUNDED_DUE"]
    check("T1 blueprint 7-month table: contributions", [r["contribution"] for r in rows] == [inr(x) for x in exp_contrib])
    check("T1 blueprint 7-month table: closing reserve", [r["closing_reserve"] for r in rows] == [inr(x) for x in exp_reserve])
    check("T1 blueprint 7-month table: status, first gap at M7", [r["status"] for r in rows] == exp_status and gap == 7)

    # T2 - idempotency: same settled payout id delivered twice -> one allocation
    L = Ledger(Params())
    d1, _ = L.payout_event("P1", inr(10000), 1)
    d2, why = L.payout_event("P1", inr(10000), 1)
    check("T2 duplicate event id ignored", d1 == inr(100) and d2 == 0 and why == "DUPLICATE_IGNORED")

    # T3 - atomic cap across concurrent events in one cap window (C = 200)
    L = Ledger(Params())
    a, _ = L.payout_event("A", inr(15000), 1)      # 150
    b, why = L.payout_event("B", inr(15000), 1)    # wants 150, only 50 cap left
    c, why2 = L.payout_event("C", inr(15000), 1)   # cap exhausted
    check("T3 cap shared across concurrent events", (a, b, c) == (inr(150), inr(50), 0) and why == "CAP_BINDING" and why2 == "CAP_REACHED")

    # T4 - pending counts toward target (no overshoot) but not toward premium
    L = Ledger(Params(target_mult=1.0, cap=inr(10000)))    # target 100
    x, _ = L.payout_event("X", inr(20000), 1)              # wants 200, target shortfall 100
    y, why = L.payout_event("Y", inr(20000), 1)            # pending already fills target
    check("T4 target not overshot by pending funds", x == inr(100) and y == 0 and why == "TARGET_MET")
    check("T4 pending money cannot pay a premium", L.premium_due() is False)
    L.settle("X")
    check("T4 after bank confirmation premium is payable", L.premium_due() is True)

    # T5 - failed settlement releases pending AND cap headroom
    L = Ledger(Params())
    L.payout_event("F1", inr(20000), 1)                    # 200, cap now exhausted
    L.fail("F1")
    z, _ = L.payout_event("F2", inr(20000), 1)
    check("T5 failed transfer releases cap headroom", z == inr(200) and L.pending == inr(200) and L.confirmed == 0)

    # T6 - consent revoked / paused: nothing taken, reserve untouched
    L = Ledger(Params(seed_reserve=inr(300)))
    p_, why = L.payout_event("N1", inr(20000), 1, consent=False)
    q_, why2 = L.payout_event("N2", inr(20000), 1, paused=True)
    check("T6 no deduction without consent or when paused", p_ == q_ == 0 and why == "NO_CONSENT" and why2 == "PAUSED" and L.confirmed == inr(300))

    # T7 - reversal handling (documented design choice)
    L = Ledger(Params())
    L.payout_event("R1", inr(10000), 1)
    L.reverse_payout("R1")                                  # still pending -> cancelled, cap freed
    check("T7a reversal of pending contribution cancels it", L.pending == 0 and L.alloc[0] == 0)
    L.payout_event("R2", inr(10000), 1); L.settle("R2")
    L.reverse_payout("R2")                                  # confirmed -> worker's money stays
    check("T7b reversal after confirmation keeps worker's earmarked funds", L.confirmed == inr(100) and L.events["R2"]["state"] == "REVERSED_KEPT")

    # T8 - full reserve, zero income: exactly three dues funded then gap (blueprint p.8)
    rows, gap = run_policy([inr(0)] * 6, Params(seed_reserve=inr(300)))
    check("T8 3 x P reserve bridges exactly three dues, 4th due unfunded", gap == 5 and [r["due_funded"] for r in rows[:4]] == [0, inr(100), inr(100), inr(100)])

    # T9 - structural deficit: Rs 8,000/month steady earner, r = 1% -> Rs 80 < Rs 100
    rows, gap = run_policy([inr(8000)] * 12, Params())
    check("T9 Rs 8,000 earner fails at FIRST renewal (reserve Rs 80 < Rs 100)", gap == 2 and rows[0]["closing_reserve"] == inr(80))

    # T10 - seasonal Rs 20,000 once a quarter: rate-limited (1% = 200 < 300 dues)
    q = [inr(20000), 0, 0] * 4
    _, gap_base = run_policy(q, Params())                                         # r=1%   monthly cap
    _, gap_r15 = run_policy(q, Params(rate_bp=150))                               # r=1.5% monthly cap (cap clips it)
    _, gap_r15q = run_policy(q, Params(rate_bp=150, cap=inr(600), cap_window=3))  # r=1.5% quarterly cap window
    check("T10 seasonal earner: 1% fails (gap M4); 1.5% with MONTHLY cap still fails (cap clips Rs 300 to Rs 200); "
          "1.5% with QUARTERLY cap window survives 12 months",
          gap_base == 4 and gap_r15 == 4 and gap_r15q is None, f"{gap_base} {gap_r15} {gap_r15q}")

    # T11 - cap binding vs quarterly cap window
    L1 = Ledger(Params(cap=inr(200), cap_window=1)); d_m, why_m = L1.payout_event("S", inr(40000), 1)
    L3 = Ledger(Params(cap=inr(600), cap_window=3)); d_q, why_q = L3.payout_event("S", inr(40000), 1)
    check("T11 monthly cap binds at Rs 200; quarterly window allows Rs 300 (target)", d_m == inr(200) and why_m == "CAP_BINDING" and d_q == inr(300) and why_q == "TARGET_BINDING")

    # T12 - withdrawal collapses reserve even with income (blueprint p.8)
    rows, gap = run_policy([inr(20000)] * 6, Params(), withdrawals={3: inr(300)})
    check("T12 unexpected withdrawal reduces reserve; earmark is not a guarantee", rows[2]["closing_reserve"] == 0)

    # T13 - integer paise: no float drift on repeated small events
    L = Ledger(Params(cap=inr(10**6), target_mult=10**6))
    for i in range(1000):
        L.payout_event(f"T{i}", 4999, 1)                    # Rs 49.99 -> 49 paise each (floor)
    check("T13 floor rounding in paise, no float drift", L.pending == 1000 * (4999 * 100 // 10000))

    print(f"\n{ok} checks passed")


# --------------------------------------------------------------------------- synthetic cohorts
def _clip(x):  # payouts cannot be negative
    return max(0.0, x)


def gen_payouts(arch: str, months: int, rng: random.Random):
    """Synthetic monthly SETTLED PAYOUT paths (INR). Invented to stress the mechanism."""
    if arch == "A steady high (Rs 20k)":
        return [inr(_clip(rng.gauss(20000, 2000))) for _ in range(months)]
    if arch == "B steady mid (Rs 15k)":
        return [inr(_clip(rng.gauss(15000, 3000))) for _ in range(months)]
    if arch == "C steady low (Rs 8k)":
        return [inr(_clip(rng.gauss(8000, 1600))) for _ in range(months)]
    if arch == "D intermittent (2-state)":
        p_ai, p_ia = 0.12, 0.40                              # active->inactive, inactive->active
        active = rng.random() < p_ia / (p_ai + p_ia)
        out = []
        for _ in range(months):
            out.append(inr(_clip(rng.gauss(16000, 4000))) if active else 0)
            active = (rng.random() > p_ai) if active else (rng.random() < p_ia)
        return out
    if arch == "E seasonal (Rs 20k/qtr)":
        ph = rng.randrange(3)
        return [inr(_clip(rng.gauss(20000, 3000))) if (m + ph) % 3 == 0 else 0 for m in range(months)]
    if arch == "F multi-platform, 50% integrated + 2-mo gap/yr":
        out = []
        for y in range(0, months, 12):
            gap_start = rng.randrange(0, 11)
            for m in range(12):
                if y + m >= months:
                    break
                tot = 0 if gap_start <= m < gap_start + 2 else _clip(rng.gauss(15000, 3000))
                out.append(inr(tot * 0.5))                   # only the integrated half is visible
        return out
    raise KeyError(arch)


ARCHETYPES = ["A steady high (Rs 20k)", "B steady mid (Rs 15k)", "C steady low (Rs 8k)",
              "D intermittent (2-state)", "E seasonal (Rs 20k/qtr)",
              "F multi-platform, 50% integrated + 2-mo gap/yr"]

EXPECTED_ANNUAL_PAYOUT = {   # of the INTEGRATED, visible payout stream (INR/yr) - used for calibration (assumes the platform/insurer knows the worker's true mean payout: an upper bound)
    "A steady high (Rs 20k)": 240000, "B steady mid (Rs 15k)": 180000, "C steady low (Rs 8k)": 96000,
    "D intermittent (2-state)": 16000 * 12 * (0.40 / 0.52), "E seasonal (Rs 20k/qtr)": 80000,
    "F multi-platform, 50% integrated + 2-mo gap/yr": 15000 * 10 * 0.5,
}

BASE = Params()
# name -> (Params, calibrated_rate?)   calibrated: r_i = clamp(1.15 x 12P / expected annual payout, 1%, 5%) + 3-month cap window
DESIGNS = {
    "1 base: r1% C200/mo B*3P": (BASE, False),
    "2 flat r=2%": (replace(BASE, rate_bp=200), False),
    "3 calibrated-up r + qtr cap window": (BASE, True),
    "4 seed reserve 2P at enrolment": (replace(BASE, seed_reserve=2 * BASE.premium), False),
    "5 target B*=6P": (replace(BASE, target_mult=6.0), False),
    "6 price proxy Rs 436/12 = 36.33/mo": (replace(BASE, premium=inr(436 / 12)), False),
    "7 combined: 3 + 4": (replace(BASE, seed_reserve=2 * BASE.premium), True),
    "8 combined + target B*=6P": (replace(BASE, seed_reserve=2 * BASE.premium, target_mult=6.0), True),
}


def survival(arch, params, rng, months=24, n=3000, calibrated=False):
    ok12 = ok24 = 0
    gaps = []
    for _ in range(n):
        pay = gen_payouts(arch, months, rng)
        p = params
        if calibrated:
            r = min(0.05, max(0.01, 1.15 * 12 * p.premium / 100 / EXPECTED_ANNUAL_PAYOUT[arch]))
            # calibrated rate needs a cap WINDOW as well (see test T10): 3-month window, cap = 3 x monthly cap. Calibrate UP only: never below base 1%.
            p = replace(p, rate_bp=int(round(r * 10000)), cap=3 * p.cap, cap_window=3)
        _, gap = run_policy(pay, p, keep_modelling_after_gap=False)
        ok12 += (gap is None or gap > 12)
        ok24 += (gap is None)
        if gap:
            gaps.append(gap)
    gaps.sort()
    return ok12 / n, ok24 / n, (gaps[len(gaps) // 2] if gaps else None)


def montecarlo():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    print("Share of synthetic workers whose cover stays FUNDED for the whole window (no unfunded premium due)")
    print("P = Rs 100/mo (design 6: Rs 36.33/mo). Month 1 premium paid separately. No grace, no sponsor, no withdrawals.\n")
    head = f"{'archetype':<48}" + "".join(f"{k.split(':')[0][:2].strip():>7}" for k in DESIGNS)
    print(f"{'archetype \\ design (24-month survival)':<48}" + "".join(f"{k[:1]:>7}" for k in DESIGNS))
    for arch in ARCHETYPES:
        line = f"{arch:<48}"
        for dname, (params, cal) in DESIGNS.items():
            rng = random.Random(20261219)                      # same seed -> same worker paths across designs
            s12, s24, med = survival(arch, params, rng, calibrated=cal)
            rows.append(dict(archetype=arch, design=dname, survive_12m=round(s12, 4), survive_24m=round(s24, 4),
                             median_first_gap_month=med))
            line += f"{s24:>7.0%}"
        print(line)
    print("\nDesign key: " + " | ".join(DESIGNS))
    with open(os.path.join(OUT, "monte_carlo_results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    print("\nAnalytic sustainability thresholds (steady state, 12 months, enough target headroom):")
    print("  need  r x avg_monthly_payout >= P   =>   avg payout >= P / r")
    for P in (100, 436 / 12):
        for r in (0.01, 0.02):
            print(f"  P = Rs {P:6.2f}/mo, r = {r:.0%}:  avg monthly settled payout >= Rs {P / r:,.0f};   "
                  f"min share of months active at Rs 18k payout = {P / (r * 18000):.0%}")


# --------------------------------------------------------------------------- fixture
def fixture():
    """Synthetic regression fixture: event log + expected ledger outcome (generated by the engine and
    checked against hand-computed values in tests()). Not real data."""
    os.makedirs(OUT, exist_ok=True)
    P = Params()
    L = Ledger(P)
    log = [  # case, partner, worker_token, payout_id, month, amount_inr, action
        ("normal payout, rate binding", "PARTNER_X", "w_0001", "pay-1001", 1, 6000, "alloc+settle"),
        ("duplicate delivery of same payout id", "PARTNER_X", "w_0001", "pay-1001", 1, 6000, "alloc"),
        ("second payout, cap binds", "PARTNER_X", "w_0001", "pay-1002", 1, 20000, "alloc+settle"),
        ("cap exhausted", "PARTNER_X", "w_0001", "pay-1003", 1, 9000, "alloc+settle"),
        ("next month, bank transfer fails", "PARTNER_X", "w_0001", "pay-1004", 2, 15000, "alloc+fail"),
        ("retry after failure (new id), headroom released", "PARTNER_X", "w_0001", "pay-1005", 2, 15000, "alloc+settle"),
        ("worker paused deductions", "PARTNER_X", "w_0001", "pay-1006", 3, 18000, "paused"),
        ("platform reverses a still-pending payout", "PARTNER_X", "w_0001", "pay-1007", 4, 12000, "alloc+reverse"),
        ("no payout month (zero-income)", "PARTNER_X", "w_0001", "pay-1008", 5, 0, "alloc+settle"),
    ]
    rows = []
    for case, partner, wt, pid, month, amt, action in log:
        d, why = L.payout_event(pid, inr(amt), month, paused=(action == "paused"))
        if action == "alloc+settle":
            L.settle(pid)
        elif action == "alloc+fail":
            L.fail(pid)
        elif action == "alloc+reverse":
            L.reverse_payout(pid)
        rows.append(dict(test_case=case, partner_id=partner, worker_token=wt, settled_payout_id=pid, month=month,
                         settled_amount_inr=amt, action=action, decision=why, allocated_inr=fmt(d).replace(",", ""),
                         confirmed_reserve_inr=fmt(L.confirmed).replace(",", ""),
                         pending_inr=fmt(L.pending).replace(",", "")))
    with open(os.path.join(OUT, "synthetic_event_log_sample.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for r in rows:
        print(f"{r['settled_payout_id']:<9} m{r['month']} amt={r['settled_amount_inr']:>6} -> {r['decision']:<17}"
              f" alloc={r['allocated_inr']:>7} confirmed={r['confirmed_reserve_inr']:>7} pending={r['pending_inr']:>7}  [{r['test_case']}]")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("test", "all"):
        print("== edge-case tests =="); tests()
    if cmd in ("montecarlo", "all"):
        print("\n== synthetic cohort stress =="); montecarlo()
    if cmd in ("fixture", "all"):
        print("\n== synthetic fixture =="); fixture()
