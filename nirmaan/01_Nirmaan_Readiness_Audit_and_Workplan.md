# Nirmaan 2.0 — Readiness Audit, Modeling Packet and Work Plan

**Stage:** solution development → pre-submission (Round 1). **Date:** 19 Dec 2026. **Inputs:** 01 Problem Discovery Guide, 03 Nirmaan Blueprint, 04 Nirmaan Master Continuation Prompt, plus public checks run today.
**Status of everything below:** analysis and hypotheses. Nothing here is a measured result, an approved product, or legal advice.

> **Privacy note:** the GitHub repo `sbi_hackathon` is **public**. This folder is untracked and nothing has been committed or pushed. Do not `git add` it unless you are happy for the concept to be public.

Evidence tags used throughout: **[Src-2°]** reported by a secondary source (news / explainer, found by web search today, primary document not yet read by me) · **[BP]** taken from your blueprint, not re-verified · **[Hyp]** hypothesis · **[Synth]** output of my synthetic model, an assumption-driven diagnostic and not evidence about real workers · **[Open]** unresolved.

---

## 0. Decision: Nirmaan 2.0 is the stronger concept; CollateralLine is parked

### 0.1 Scorecard (same 8 criteria and weights as your earlier readiness score)

| Criterion | Weight | Nirmaan 2.0 | CollateralLine (A+B blended) | CollateralLine Track A only |
|---|---:|---:|---:|---:|
| Life-insurance fit | 15 | 4.0 | 3.0 | 3.0 |
| Significance | 15 | 4.0 | 3.0 | 3.0 |
| Innovation | 10 | 3.0 | 2.5 | 2.0 |
| Scalability | 10 | 3.0 | 4.0 | 4.0 |
| Economics | 15 | 2.5 | 3.0 | 3.0 |
| Actuarial / regulatory | 15 | 3.5 | 2.0 | 3.5 |
| Adoption | 10 | 3.0 | 3.0 | 3.0 |
| Technology | 10 | 4.0 | 3.5 | 3.5 |
| **Weighted total /100** | | **68.0** | **59.0** | **62.5** |

These are my subjective 1–5 priors, not measurements and not the judges' criteria. My 68 is lower than the earlier 78 because I scored economics (2.5) and adoption more strictly. The concept is the same. Robustness check (`model/concept_selection.py`, 20,000 draws, weights jittered around base, each score ±0.75): **Nirmaan ahead in 94.7% of draws**, median margin 9.0 points (5th–95th percentile −0.2 to +18.4).

**What would flip it, stated honestly:**
- If IRDAI/legal counsel gave written clearance for bank security over ULIP rights, CollateralLine rises to about 69 against Nirmaan's 68. That is a near tie, and it is not obtainable in the 6 days before registration closes.
- If your field evidence turns out unfavourable (no real discontinuity, or affordability rather than timing is the barrier), Nirmaan drops to about 60.5 against CollateralLine's 59. Nirmaan's lead is therefore conditional on research questions RQ1–RQ3 holding up.

### 0.2 Why Nirmaan (five reasons)
1. **CollateralLine's headline is prohibited.** Your blueprint cites IRDAI Master Circular (12 Jun 2024) para 50, "Loans shall not be allowed under the Unit Linked Insurance Products". Press coverage of the same circular is consistent: the policy-loan mandate covers non-linked savings products with surrender value, and ULIPs are excluded **[Src-2°]**. I did not read the primary text. A two-minute pitch would have to open by conceding that its flagship cannot be done.
2. **CollateralLine's feasible remainder (Track A) overlaps what SBI Life already runs.** Your own source list shows SmartCare withdrawals and quotations and a Surrender Prevention Tool reaching 91% of surrenderable policies **[BP]**. The first judge question writes itself: "isn't this partial withdrawal plus a retention note?"
3. **Theme fit.** The challenge is relevance to future consumers whose careers and obligations are changing. Flexible-work earners fit that directly. Post-lock-in ULIP holders are existing mid-career customers. My search did not find the words "Gen Z" in any launch coverage (press says "consumers of tomorrow"), so confirm the portal's exact wording **[Open]**.
4. **Nirmaan has a statutory-prohibition-free path**: premium funding and continuity on approved products over existing bank rails. Its risks are commercial and behavioural, which research can test.
5. **There is now adjacent evidence of a continuity failure.** PMJJBY shows about 26.9 crore cumulative enrolments against about 12.6 crore active (Feb 2026), and low balance at the annual auto-debit is the lapse mechanism most sources cite **[Src-2°]**. This is not a lapse rate: the gap also contains deaths, age-outs past 55, duplicates and deliberate exits. It is not gig-specific either. It is still the only hard signal I found that a payment-timing failure exists at scale.

### 0.3 What I kept from CollateralLine
Its discipline is worth copying: a 90-day primary outcome, an explicit "no loophole" stance, a bank/insurer P&L split. Its ULIP retention idea stays parked. As you asked, it belongs in its own chat, so I have not blended it into this workspace.

### 0.4 Three time-critical checks today
1. **Registration closes 25 Dec 2026**, teams of 3–4 **[Src-2°]**. Press says participation is limited to students of eligible campuses (about 200 B-schools). Confirm on ideationx3.com that your team is eligible. If it is not, nothing below matters.
2. **Round-1 format.** Your 01 guide says a 2-minute video or 2-slide PPT, submission 27 Dec, and a detailed round (10-slide PPT plus 2-minute video) by 17 Jan 2027. My search did not confirm the 3.0 format; it only confirmed that the prior edition's Round 1 was a 2-minute video **[Open]**. Check the portal.
3. Do not attach a "Gen Z" label to gig workers. Say "emerging flexible-work earners".

---

## 1. What changed since the blueprint (new evidence and decision log)

All rows are **[Src-2°]** from web search on 19 Dec 2026. Primary links are given for you to read before any claim goes into a slide.

| # | Finding | Why it matters for Nirmaan | Primary to verify |
|---|---|---|---|
| E1 | Social Security Code in force **21 Nov 2025**. Social Security (Central) Rules 2026 reported notified **8 May 2026** (one analysis). Aggregator contribution of **1–2% of turnover, capped at 5% of payouts to workers**: early reports said live, but a Sep 2026 analysis says the rate and start date were **not yet notified**. Conflicting. | Variant C (sponsor-funded base) becomes a real, legally anchored option, but the money is not assumed. | PIB factsheet `pib.gov.in/FactsheetDetails.aspx?Id=150554`; Gazette / MoLE |
| E2 | Draft central rules: benefits require **90 days/yr with an aggregator, 120 days across several aggregators**; days counted per platform. Draft, and reports differ on wording. | Public cover is **activity-contingent**. A worker-owned, activity-independent policy is differentiated. It also confirms that discontinuity on inactivity is a live policy design issue. | Draft Social Security (Central) Rules; Inc42 / Quint coverage |
| E3 | **Karnataka Act 72 of 2025**: welfare fee **1–5% of each payout**; Welfare Board constituted; a central payment and fee verification system records all platform payouts. Benefit amounts differ between the 2024 draft (₹2 L life + ₹2 L accident) and the Act, and I could not confirm the final text. | A statutory payout-event feed already exists in one state. It is a possible integration route, but **access is not assumed**. It is also a competitor: state-funded cover could make Nirmaan's base cover redundant there. | `indiacode.nic.in/handle/123456789/22201` |
| E4 | Centre drafting a **life + accident cover scheme** for gig workers (Business Standard, Mar 2026). No funding or launch details found. | Biggest strategic threat and biggest tailwind. Nirmaan should be framed as the **continuity and funding rail**, not as the only source of cover. | Ministry of Labour releases |
| E5 | **PMJJBY** ₹436 / ₹2 L, renewal to age 55, ~30-day lien after renewal or re-entry, reinstatement needs underwriting; 26.88 cr cumulative vs 12.64 cr active (Feb 2026); Gujarat reports 34 lakh policies discontinued in 5 years. | Price benchmark: ₹436/yr = **₹36.33/month, which is 2.75× cheaper than the blueprint's illustrative ₹100/month**. Also the best available evidence of a payment-timing lapse mechanism. | PIB PRID 2267143, 2259251; jansuraksha.gov.in FAQ |
| E6 | Platform-provided insurance is described as mostly **accident-centric**; one source says natural death is almost never covered; workers dispute claim experience (Inc42). Commercial pages, so weak. | Supports R1 (mortality gap), but only after you read actual Swiggy/Zomato/Uber certificates. | Company policy documents |
| E7 | DPDP Rules notified Nov 2025, most obligations phased over ~18 months (your CollateralLine blueprint's reading) | Data design must be consent-first from day one. Confirm dates. | MeitY notification |

### Decision log

| ID | Old baseline | Change | Reason / evidence | Implication |
|---|---|---|---|---|
| DL-1 | Pitch as a new gig-worker product | Pitch as a **continuity and funding rail for approved covers**. SBI Life micro/term is the primary; PMJJBY is the benchmark and a second use case to test. | E4, E5. Avoids new-product approval and a head-on PMJJBY price comparison. Speaks the insurer's own KPI (persistency: 13M 87.9% / 25M 78.0% / 61M 58.1% **[BP]**). | Proposed, needs your approval (see §7) |
| DL-2 | r = 1% flat, cap ₹200/month, B* = 3P, no seed | **Calibrate-up rate, 3-month cap window, ₹2P seed at enrolment, volatility-aware target** | Tests T9–T11 and Monte Carlo (§5.5): the base design fails ₹8k, seasonal and partially-integrated workers outright | Parameters, not concept, change |
| DL-3 | Platform match "optional" | Sponsor arm elevated to a **designed pilot arm**, funded from E1/E3 channels only if they materialise | E1, E3 | Never assume the money |
| DL-4 | Reserve "keeps cover for three months" | Keep wording conditional. **Intermittent earners stay gapped in the model** even in the best design (63% funded at 24 months). | §5.5 | Pitch must not imply universal continuity |

---

## 2. Readiness audit

### 2.1 Established vs unverified facts

| Claim | Status | Note |
|---|---|---|
| Gig workers 7.7 M (2020–21), 23.5 M projected (2029–30), NITI Aayog 2022 | **[BP]** estimate, not an active count | Do not call it current |
| ~40% of gig workers earn < ₹15,000/month (Economic Survey 2025–26) | **[BP]** | Check definition (payout vs net, which sample) |
| ~3 in 10 surveyed gig workers own term cover; 9 in 10 prioritise family goals (Axis Max/Kantar IPQ 7.0) | **[BP]** survey-specific | Not national, not causal |
| Policybazaar 2025–26: term aware 61.2%, considered 21.9%, own 6.6% | **[BP]** from 01 guide | Cross-section, not a funnel |
| PMJJBY ₹436 / ₹2 L; cumulative vs active enrolments | **[Src-2°]** | Read PIB / FAQ |
| SBI Life Group Micro Shield: one-year renewable group term, monthly to annual modes, microinsurance limit ≤ ₹2 L | **[BP]** | Read wording: eligibility, who is the policyholder, portability |
| Pricing, mortality, CAC, claims cost, lapse rates | **None obtained** | All blueprint numbers are illustrative |
| Platform integration, bank earmark product, SBI Life willingness | **None obtained** | Zero commitments exist |

### 2.2 Assumptions register

| # | Assumption | If wrong | Test |
|---|---|---|---|
| A1 | Target workers have dependants or obligations (real need) | No need → do not sell. Segment narrows. | RQ3 |
| A2 | Existing options (PMJJBY, individual term + autopay, platform cover) leave a gap net of valid cover | **No gap → Nirmaan falls** | RQ1, RQ3 |
| A3 | Lapse is driven by payment timing and activity gaps, not lack of interest or mis-selling | Wrong root cause. Re-route to P4/P5. | RQ1 |
| A4 | Workers opt in to a payout-linked earmark and don't raid it | Reserve = ordinary savings. Benefit over autopay disappears. | Pilot arm vs ordinary autopay |
| A5 | A bank can hold a per-worker earmark (sub-account / sweep) and run mandates | Funds-flow redesign, or the product dies | RQ5 |
| A6 | Settled-payout events are obtainable (platform batch file, bank-credit trigger, or state system) | Fall back to bank-credit trigger or direct payment | RQ5 |
| A7 | An approved product exists at a workable price (₹36–100/month for ₹2 L) | Without it nothing runs | Insurer |
| A8 | Higher persistency does not break pricing | Many term prices lean on lapse. Fewer lapses means more claims against the premium collected. Actuary must re-price on lower lapse. | Insurer |
| A9 | 1–2% of payout is affordable out of net income | Affordability is the barrier, so sponsor only | RQ2 |
| A10 | Inactivity spells are short relative to B* | Reserve horizon too short → need grace / sponsor / revival | RQ4 |

### 2.3 Highest-risk unknowns (impact × uncertainty)

1. **U1 Is there a real, un-served continuity gap among platform workers?** (A2, A3) Falsifies the whole concept.
2. **U2 Net-income affordability and willingness to pay.** (A9) ₹100/month is 1.25% of a ₹8,000/month payout, but payout is not disposable income.
3. **U3 Inactivity and switching spell distribution.** (A10) Sets reserve size. The model's weakest segment is intermittent earners.
4. **U4 Funds-flow legality and architecture.** (A5) Who holds the earmark, who is the policyholder, what mandates.
5. **U5 Payout-event access.** (A6)
6. **U6 Price and economics.** (A7, A8)
7. **U7 State/central cover making base cover redundant.** (E3, E4)

### 2.4 Causal links and the evidence still needed

| Link | Evidence now | Evidence required | Falsifier |
|---|---|---|---|
| L1 Flexible work → irregular settled income | Economic Survey / NITI context **[BP]** | Own payout histories (30–40 workers) | Most workers' monthly payouts are stable |
| L2 Irregular income → balance < premium on due date | PMJJBY low-balance lapse mechanism **[Src-2°]**; **no gig-specific data** | % of months with balance < ₹100 / ₹436 on the 1st; past lapse causes | Lapses are rare or driven by other causes |
| L3 Inactivity / platform exit → cover loss | Public benefits are activity-contingent (E2) **[Src-2°]** | Actual certificates and exit terms | Workers' valid cover is unaffected by activity |
| L4 Earmarked reserve → better continuity than ordinary autopay | **Only synthetic** (§5.5). It works only if the earmark is more reliable than the general balance. | Pilot arm comparison; commitment-device behaviour | Funded days equal in both arms |
| L5 Continuity → dependants protected | Logic only | Need and adequacy assessment (gap = max(0, L − R)) | Cover amount too small to matter |

---

## 3. Critical research questions (3–5) with kill criteria

Thresholds are my proposals; agree them with your team **before** seeing data.

| RQ | Question | Minimum evidence | Kill / pivot if |
|---|---|---|---|
| **RQ1 Discontinuity** | Of platform workers who ever held life cover (individual, PMJJBY, other), what share had a lapse or gap in the last 24 months, and what was the proximate cause (balance on due date / no work / switched app / lost interest / price / mis-selling)? | 30–40 purposive interviews + 5 insurance or platform professionals; read ≥ 5 actual benefit certificates | < ~10% ever lapsed, or most lapses are "lost interest / mis-sold" (then P4/P5, not P3/P7) |
| **RQ2 Timing vs affordability** | In the same sample: months with balance < ₹100/₹436 on the 1st; typical settled payout vs net income after fuel/fees/rent; stated willingness to pay ₹/month | Same interviews + 3 months of bank/payout screenshots from willing participants | Net income too low to carry even ₹36/month → sponsor-only (Variant C), and the "smoothing" claim is dropped |
| **RQ3 Alternatives and need** | What do platform and state benefits actually pay (natural death?), who holds PMJJBY or another ₹2 L+ cover, who has dependants? Net gap after valid cover | Certificate review; PMJJBY/state coverage questions | Most targeted workers already hold valid ≥ ₹2 L natural-death cover |
| **RQ4 Spells** | Distribution of inactivity and platform-switching gaps (months) | Work histories from interviews; platform/state data later | Spells mostly ≤ 1–2 months → reserve is oversized; mostly > 6 → reserve is the wrong tool |
| **RQ5 Operability** | Which institution can lawfully hold a per-worker earmark and run payout-linked collections, and which source can supply settled-payout events? | 2–3 conversations (bank / insurer / platform or alumni network); documents | No lawful holder or event source → redesign (e.g. bank-credit trigger) or drop |

---

## 4. Variants A / B / C against real constraints

| | A. Annual-first | B. Monthly + reserve | C. Sponsor base + voluntary top-up |
|---|---|---|---|
| Upfront barrier | ₹436–1,200 at once | ₹100 (+ seed) | Near zero for worker |
| Continuity within term | Strongest | Conditional (§5.5) | Depends on sponsor |
| Renewal cliff | Yes: the PMJJBY failure mode | Smoothed | Sponsor-dependent |
| Platform / state dependency | Low | Medium (event source) | **High** |
| Regulatory novelty | Lowest | Medium (earmark, mandates) | Medium (contribution legality, E1/E3) |
| Synthetic result (24-mo funded) | n/a, binary | Weak at base params; strong with DL-2 fixes except intermittent | n/a, outside the model |
| Biggest failure mode | Workers can't pay lump sum | Earmark raided; spells > horizon | Sponsor never funds |

**Provisional pilot architecture (not a contract):**
- **Core B with DL-2 parameters:** seed of 2P, income-calibrated rate (raise-only, capped at 5%), 3-month cap window, volatility-aware target.
- **A as a worker choice** for anyone with a lump sum, for example a PMJJBY-style annual premium pre-funded through a ₹36/month sinking fund.
- **C as a separate arm**, launched only if a sponsor or statutory fund actually exists.
- **Control arm:** the standard approved payment route (ordinary autopay). Never withhold appropriate cover from either arm.

**Contingencies**

| If this fails | Then |
|---|---|
| No platform partner | **Bank-credit trigger**: bank rule sweeps x% of incoming credits from a verified platform remitter into the earmark. This removes platform integration. **Feasibility unverified [Hyp]**; ask the bank. |
| No lawful per-worker earmark | Bank recurring-deposit style sub-account; or Variant A only |
| Premium above what workers will pay | Price proxy ₹36/month (design 6): 100% survive for ₹8k earners |
| Intermittent earners keep lapsing | Contractual grace and revival path from insurer; sponsor-funded base (C); direct top-up reminders; accept that some will be exited transparently |
| State scheme launches in your segment | Reposition as top-up and continuity layer on top of public cover |

---

## 5. Modeling work packet

All code is in `nirmaan/model/`. Run `python3 -I reserve_engine.py all`. **18 checks pass.** Money is integer paise; everything is synthetic.

### 5.1 Equations and units (₹ unless noted)

| Symbol | Meaning | Illustrative value |
|---|---|---|
| x | eligible settled payout per event | ₹ |
| r | contribution rate | 1% = 100 bp |
| C_w | cap per cap window w (window = k months) | ₹200 per 1 month |
| B* | reserve target = m·P | m = 3 |
| P | monthly premium due | ₹100 (**not a quote**) |
| R_c, R_p | bank-confirmed reserve, pending (allocated, unconfirmed) | ₹ |
| A_w | amount already allocated in window w (net of releases) | ₹ |
| S | seed reserve at enrolment | 2P |

1. **Allocation:** d = max(0, min(r·x, C_w − A_w, B* − R_c − R_p)), floored to paise. Pending funds count against cap and target (no overshoot) but **cannot pay a premium**.
2. **Premium rule:** pay P at due date iff R_c ≥ P. Otherwise DUE_UNFUNDED.
3. **Reserve dynamics:** R_c(t+1) = R_c(t) + Σ settled d − P·1[due paid] − W(t), where W is the withdrawal.
4. **Steady-state sustainability:** E[d] ≥ P ⇒ average monthly payout ≥ **P / r**. At P = ₹100, r = 1% that is **₹10,000/month**. At P = ₹36.33 it is ₹3,633. A buffer cannot fix a persistent deficit.
5. **Income-calibrated rate:** r_i = clamp(1.15 · 12P / X_annual, r_min = 1%, r_max = 5%). For a seasonal worker with ₹80,000/yr, r = 1.725%.
6. **Cap-window condition:** C_w ≥ r·x_peak and C_w ≥ P·k, where k is months between payouts. A monthly cap clips lumpy earners (T10).
7. **Buffer sizing:** B* ≥ P·⌈L_q⌉ with L_q the q-quantile of inactivity spells (RQ4), plus a margin proportional to income volatility. A 15% margin against a 15% payout coefficient of variation leaves no slack (§5.5, design 7 vs 8).
8. **Continuity metrics:** S(t) = P(no unfunded due by month t). Funded-day share = days with insurer-confirmed paid-through status ÷ days observed. **Insurer status is authoritative, not the ledger.**
9. **Affordability burden:** annual premium ÷ annual **net** income (net unknown; ρ = work-cost share is a research variable). At ₹8,000/month payout: ₹1,200 is 1.25% of payout, ₹436 is 0.45%.
10. **Protection gap (per 01 guide):** G = max(0, L − R_assets − valid existing cover).
11. **Insurer view (from your blueprint, still illustrative):** expected claims = N·q·S. Add lapse-adjusted exposure: **if Nirmaan improves persistency, claims per premium rise unless pricing assumed that persistency.**

### 5.2 Spreadsheet structure

| Sheet | Contents |
|---|---|
| `README` | Purpose, evidence tags, change log |
| `Assumptions` | One row per parameter: value, unit, source / status, owner, replace-by date (see §5.4) |
| `Cohorts` | Archetype generator **or** pasted observed payouts (worker_token × month) |
| `Engine` | Worker × month rows; columns below |
| `Scenarios` | Named parameter sets (base, DL-2, price proxy, sponsor) |
| `Sensitivity` | Data table: survival(24m) over r × C × B* × P × archetype |
| `Insurer` | N·q·S, costs, lapse-adjusted view, break-even q |
| `Validation` | Test cases T1–T13 + new ones with expected vs actual |
| `Dictionary` | Field definitions, units, PII classification |

`Engine` columns and formulas (A1-style, row *n*):

| Col | Field | Formula |
|---|---|---|
| A | month | index |
| B | payout_x | input |
| C | rate_amt | `=FLOOR(B*r,0.01)` |
| D | cap_left | `=MAX(0,Cw-SUMIF(window_ids,window_id,alloc))` |
| E | shortfall | `=MAX(0,Bstar-Rc_open-Rp)` |
| F | d | `=MAX(0,MIN(C,D,E))` |
| G | due_paid | `=IF(AND(month>1,status_prev="IN_FORCE"),IF(Rc_open>=P,1,0),"")` |
| H | Rc_close | `=Rc_open-G*P+F-W` |
| I | status | IN_FORCE / DUE_UNFUNDED / LAPSED_UNREVIVED |

**Example rows (engine output, base parameters):**

| Case | Month | Payout | rate_amt | d | Due funded | Closing reserve | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| Blueprint | M1 | 20,000 | 200 | 200 | first premium paid separately | 200 | IN_FORCE |
| Blueprint | M2 | 15,000 | 150 | 150 | 100 | 250 | IN_FORCE |
| Blueprint | M3 | 20,000 | 200 | 150 (target) | 100 | 300 | IN_FORCE |
| Blueprint | M7 | 0 | 0 | 0 | ₹0, 100 short | 0 | UNFUNDED_DUE |
| ₹8k steady | M1 | 8,000 | 80 | 80 | initial | 80 | IN_FORCE |
| ₹8k steady | **M2** | 8,000 | 80 | 80 | **none (₹80 < ₹100)** | 160 | **UNFUNDED_DUE** |
| Seasonal | M1 | 20,000 | 200 | 200 | initial | 200 | IN_FORCE |
| Seasonal | **M4** | 20,000 | 200 | 200 | **none (reserve 0)** | 200 | **UNFUNDED_DUE** |

> **Finding:** at base parameters a worker who earns ₹8,000 **every month** fails at the first renewal. Collections of ₹80 can never fund a ₹100 due. The same row shows another defect: the ledger keeps collecting after the lapse. See rule R-LAPSE in §5.6.

### 5.3 Policy-state machine

| State | Entry guard | Exit / transition |
|---|---|---|
| PENDING_ISSUANCE | Enrolled; first premium paid | Insurer issues → IN_FORCE. Not issued → refund path. |
| IN_FORCE (funded) | Next due covered by R_c | Due date: R_c ≥ P → stays IN_FORCE, reserve −P. Else → DUE_UNFUNDED |
| IN_FORCE (low) | R_c < next due | Alert plus direct top-up option |
| DUE_UNFUNDED | Due date, R_c < P | Inside contractual grace G (**unknown, default 0 in stress tests**): direct payment → IN_FORCE. Else → LAPSED |
| LAPSED | G elapsed without payment | Revival needs **insurer confirmation**, no backdating → REVIVAL_PENDING → IN_FORCE (new dates) |
| CLOSED | Death claim, worker exit, policy term end | Terminal |

Orthogonal consent state: **ACTIVE / PAUSED / REVOKED**. PAUSED or REVOKED stops new deductions only. It never changes an already-paid policy.

### 5.4 Assumptions register for the model

| Parameter | Value used | Status | Replace with |
|---|---|---|---|
| P | ₹100/month, or ₹36.33 (₹436/12 proxy) | Illustrative | Insurer price (age band, occupation, sum assured) |
| r, C, B* | 1%, ₹200/month, 3P | Illustrative blueprint values | Calibrated from RQ2, RQ4 |
| Payout processes (A–F) | see `gen_payouts()` | **Invented** | Observed payout histories |
| Inactivity: p(active→inactive) 0.12, p(inactive→active) 0.40 | Invented (mean active ≈ 8.3, inactive ≈ 2.5 months) | **Invented** | RQ4 data |
| Grace G | 0 | Stress assumption | Policy wording |
| q, costs, CAC, lapse | Blueprint ₹350/life, q 0.1–0.6% | Illustrative | Actuary |
| Withdrawal behaviour | None modeled | Gap | Pilot |
| Calibration (design 3/7/8) | Knows each worker's true mean payout | **Upper bound** | Trailing-12-month estimate with noise |

### 5.5 Results

**Edge-case tests (all pass):** T1 reproduces the blueprint's 7-month table exactly · T2 duplicate payout id · T3 shared cap across concurrent events · T4 pending funds count toward target but cannot pay a premium · T5 failed transfer releases cap headroom · T6 no consent / paused → no deduction · T7 payout reversal (pending → cancelled; confirmed → stays) · T8 three-due reserve bridges exactly three dues · T9 ₹8,000 earner fails at M2 · T10 seasonal: 1% fails (M4); 1.5% with monthly cap still fails because the cap clips ₹300 to ₹200; 1.5% with a quarterly window survives · T11 cap-vs-target binding · T12 withdrawal collapses the reserve · T13 paise arithmetic.

**Synthetic cohort stress [Synth]**: share of 3,000 simulated workers per cell whose cover stays funded for 24 months. Month-1 premium paid separately, no grace, no withdrawals, no sponsor. Same random paths across designs.

| Archetype | 1 base | 2 r=2% | 3 calib. + qtr window | 4 seed 2P | 5 B*=6P | 6 ₹36 price | 7 = 3+4 | **8 = 7 + B*=6P** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A steady ₹20k | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |
| B steady ₹15k | 94% | 100% | 94% | 100% | 94% | 100% | 100% | 100% |
| C steady ₹8k | **0%** | 96% | 64% | 0% | 0% | 100% | 100% | 100% |
| D intermittent (2-state) | 22% | 31% | 22% | 33% | 37% | 33% | 33% | **63%** |
| E seasonal ₹20k/quarter | **0%** | 0% | 7% | 0% | 0% | 32% | 27% | **92%** |
| F multi-platform, 50% integrated, 2-month gap | **0%** | 35% | 21% | 0% | 0% | 71% | 59% | **97%** |

**What this does and does not say**
- The blueprint's base parameters give **zero** continuity for low-income, seasonal and partly-integrated workers. The fault is parameters, not concept. Four changes fix most of it: calibrate-up rate, quarterly cap window, 2P seed, and a larger target (design 8).
- **Price matters as much as mechanism.** At the PMJJBY price proxy the ₹8k earner goes from 0% to 100% without changing the funding design. The pitch should not lead with ₹100/month.
- **Intermittent earners are the hard core** (63% best case). A 3–6 month reserve cannot bridge spells longer than its horizon. Real continuity there needs contractual grace and revival, a sponsor base, or an honest transparent exit. This is the model's most important limitation, and it rests on invented spell parameters, so RQ4 is decisive.
- Designs 3, 7, 8 are **upper bounds** (calibration assumes perfect income knowledge). Real gaps will be wider.
- **Not tested:** withdrawals (T12 shows one collapses the reserve), failed mandates, price changes at renewal, adverse selection, and the **comparison against ordinary autopay**. That comparison is the real incremental claim (L4) and can only be measured in a pilot. The mechanism's value over autopay is a commitment-device effect.

### 5.6 Validation dataset and edge cases

`model/outputs/synthetic_event_log_sample.csv`: 9 rows of synthetic events with the engine's decision, allocation and balances. It is a **regression fixture**, not ground truth. Key rows are asserted by hand in the tests. Schema: `partner_id, worker_token (pseudonymous), settled_payout_id (idempotency key), month, settled_amount_inr, action, decision, allocated_inr, confirmed_reserve_inr, pending_inr`. `model/outputs/monte_carlo_results.csv` holds the full table, including 12-month survival and median first-gap month.

**Real validation data to obtain:** de-identified worker payout histories (≥ 12 months), past lapse histories and causes, platform/state payout event samples, insurer lapse and persistency by cohort.

**Edge cases not yet implemented or tested (to do before any prototype):**

| Rule / case | Required behaviour |
|---|---|
| **R-LAPSE** | When status is DUE_UNFUNDED or LAPSED, new collections must stop or be held and flagged. The worker chooses revival or refund. **The engine currently keeps collecting.** |
| Out-of-order or late events | Month-boundary and timezone handling; late event belongs to the original window |
| Same-worker concurrent events across platforms | Atomic reservation under real concurrency (T3 is sequential only) |
| Price change at renewal | Target and due recomputed; worker re-consents |
| Mandate or bank failure at the premium date | Retry rules without duplicate debit |
| Death or claim during DUE_UNFUNDED / grace | Insurer decides; ledger never asserts cover |
| Worker-token merge or KYC mismatch | No double allocation; audit trail |
| Sub-₹1 contributions | Accrue to a minimum transfer threshold; the engine floors at paise |
| DPDP erasure vs audit retention | Retention schedule agreed with counsel |
| Direct payment during grace | Must reconcile with reserve funding |

---

## 6. Research plan and deliverables

### 6.1 Sprint to Round 1 (19–27 Dec)

| When | Action | Output |
|---|---|---|
| **Sat 19** | Check portal: eligibility, format, "Gen Z" wording. **Register.** Agree kill criteria for RQ1–RQ3. | Registered; one-page decision note |
| Sun 20 | Read the primaries behind E1–E5 and the SBI Life Group Micro Shield wording. Download one platform insurance certificate. | Verified-fact sheet replacing every [Src-2°] tag |
| Mon 21–Wed 23 | Short worker interviews (phone, 10–15 min; 3 teammates × 5–10 each) plus 2 insurance or platform contacts. Ask open questions first; do not lead toward Nirmaan. Collect cover held, lapses and why, balance on the 1st, typical payout, spells, dependants. | 15–30 coded interviews; RQ1–RQ3 first read |
| Wed 23 | Re-run the model with real payout shapes where you have them. Update DL-2 numbers. | Updated table |
| Thu 24 | Build the 2 slides or 2-minute script from §6.3 and §6.4. Red-team Q&A (§6.5). | Draft submission |
| Fri 25 | Registration deadline (holiday; do not leave it to the last day). Revise. | Final draft |
| Sat 26 – Sun 27 | Submit **a day early**. | Submitted |

Interviews are discovery, not representative proof. Say so on the slide.

### 6.2 Detailed round (to 17 Jan 2027, if shortlisted)
10-slide PPT plus 2-minute video. Add: evidence pack from the interviews, calibrated model results, dry-run prototype screens on synthetic data, one-page insurer / bank / platform stakeholder map, regulatory gate table, pilot design with a sample-size note.

### 6.3 Pitch spine (provisional)
1. **Problem:** work is flexible but protection must be continuous. PMJJBY enrolled ~26.9 cr and has ~12.6 cr active **[verify first]**, and the usual lapse cause is a low balance on a fixed date.
2. **Mechanism:** a worker-owned premium-continuity rail. A small, capped, opt-in share of settled earnings is earmarked for future premiums on an **insurer-approved** cover. The insurer, not the app, says whether cover is in force.
3. **Honest limit:** it bridges short gaps; it does not fix poverty or long inactivity.
4. **Proof plan:** control vs reserve arm, funded-days outcome, stop rules.
5. **Value to SBI Life:** persistency on a new low-ticket segment, direct customer relationship, no new unapproved product.

### 6.4 Weak claims to keep out of the pitch

1. "₹2–5 per delivery buys life cover plus a retirement pot" (retired design).
2. Near-zero customer acquisition cost; any CAC figure.
3. "Cover continues for three months no matter what." It is conditional on funding, price, withdrawals and contract terms.
4. Reserve as savings, "your money is safe / guaranteed".
5. ₹100/month as the price, or ₹2 L as "adequate". Both are illustrative.
6. "40% earn < ₹15,000" or "3 in 10 own term" stated as national or causal facts.
7. 23.5 M as the current number of gig workers.
8. "Better than PMJJBY" or "replaces PMJJBY". Never claim a price advantage.
9. Pension or retirement. It dilutes the life focus; at most a future-phase line.
10. Any integration, approval, partnership or API as secured: platform, e-Shram, UPI, insurer, bank.
11. "Persistency will rise X%": there is no data.
12. Calling workers "Gen Z".
13. "Solves irregular income": the model shows intermittent earners stay gapped.
14. Inferring insurance status from delivery counts.
15. "Aggregator 1–2% levy funds this": the rate is reportedly not yet notified.

### 6.5 Hard judge questions to prepare
Why not PMJJBY or ordinary autopay? · Who holds the money? · What if the platform won't integrate? · What price, and who approved it? · Doesn't better persistency hurt term pricing? · What if the government launches free cover? · What happens at lapse and who tells the worker? · What did the workers you spoke to actually say?

### 6.6 Deliverables checklist

- [ ] Eligibility / format / registration confirmed (**19 Dec**)
- [ ] Verified-fact sheet with primary sources (20 Dec)
- [ ] 15–30 coded interviews + 2 expert calls (23 Dec)
- [ ] Updated model run with any real shapes; decision log updated (23 Dec)
- [ ] 2-slide PPT or 2-minute script; red-team Q&A (24 Dec)
- [ ] Submission uploaded (26 Dec, a day before 27 Dec)
- [ ] After Round 1: 10-slide deck, prototype dry-run, pilot design, stakeholder map

---

## 7. Next actions (priority order) and the one decision

1. **Check eligibility and format on ideationx3.com and register** (today).
2. **Decide the positioning (below).**
3. Read the primaries for E1–E5 and the Group Micro Shield wording (Sunday).
4. Run the 15–30 interviews with the RQ1–RQ3 instrument (Mon–Wed).
5. Re-run the model with real shapes; lock parameters (Wed).
6. Draft, red-team and submit (Thu–Sat).

### The single most important decision
**Do you pitch Nirmaan as a continuity-and-funding rail on approved SBI Life covers, with PMJJBY as the benchmark (my recommendation, DL-1), or as a new gig-worker insurance product?**

I recommend the rail, because it avoids an unwinnable price comparison with PMJJBY and a new-product approval gap, and it speaks SBI Life's own persistency metric. The cost is that the pitch is less "product-y" and more infrastructure.

---

## 8. Files

| File | What it is |
|---|---|
| `nirmaan/01_Nirmaan_Readiness_Audit_and_Workplan.md` | This document |
| `nirmaan/model/reserve_engine.py` | Reference ledger, tests (T1–T13), synthetic cohort stress, fixture generator |
| `nirmaan/model/concept_selection.py` | Scorecard and robustness check |
| `nirmaan/model/outputs/monte_carlo_results.csv` | Full stress results |
| `nirmaan/model/outputs/synthetic_event_log_sample.csv` | Regression fixture |

## 9. Sources (secondary, found 19 Dec 2026; verify primaries before use)
- IdeationX 3.0 launch coverage: mediainfoline.com (brand/sbi-life-launches-ideationx-3-0-the-national-innovation-challenge-for-b-school-students)
- IRDAI Master Circular on Life Insurance Products, 12 Jun 2024, Ref IRDAI/ACTL/MSTCIR/MISC/89/6/2024; press: Business Standard, Business Today (12 Jun 2024); text copy: taxguru.in
- PMJJBY: Drishti IAS (Reforming India's insurance sector, 26 Nov 2026); PIB PRID 2267143 and 2259251; deshgujarat.com (3 Feb 2026); jansuraksha.gov.in FAQ
- Social Security Code and rules: PIB factsheet Id=150554; Taxmann and IMPRI analyses (via search); Inc42 / Quint on the 90/120-day draft rule
- Karnataka Platform-Based Gig Workers (Social Security and Welfare) Act 2025: indiacode.nic.in/handle/123456789/22201; PRS India; YourStory (Jan 2026)
- Centre's draft life and accident scheme: Business Standard (13 Mar 2026); Business Today (29 May 2026)
- Everything marked [BP]: your 01 guide, 03 blueprint and 04 prompt
