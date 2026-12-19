#!/usr/bin/env python3
"""
Concept selection scorecard: Nirmaan 2.0 vs CollateralLine.

Uses the SAME eight criteria and weights as the project's earlier readiness score
(life fit 15, significance 15, innovation 10, scalability 10, economics 15,
actuarial/regulatory 15, adoption 10, technology 10).

Scores are the analyst's SUBJECTIVE 1-5 judgements from the two blueprints + public checks
on 19 Dec 2026. They are priors, not measurements, and not the judges' criteria.
The Monte Carlo only tests whether the ranking is robust to weight and score noise.
"""
import random

CRITERIA = ["Life-insurance fit", "Significance", "Innovation", "Scalability",
            "Economics", "Actuarial/regulatory", "Adoption", "Technology"]
WEIGHTS = [15, 15, 10, 10, 15, 15, 10, 10]

#                     LIF  SIG  INN  SCA  ECO  REG  ADO  TEC
NIRMAAN         = [4.0, 4.0, 3.0, 3.0, 2.5, 3.5, 3.0, 4.0]
COLLATERALLINE  = [3.0, 3.0, 2.5, 4.0, 3.0, 2.0, 3.0, 3.5]   # blended A (feasible) + B (blocked)
COLLATERAL_A    = [3.0, 3.0, 2.0, 4.0, 3.0, 3.5, 3.0, 3.5]   # Track A only, generous on regulation


def total(scores, weights=WEIGHTS):
    return sum(s * w for s, w in zip(scores, weights)) / sum(weights) * 20  # -> /100


def dirichlet(rng, alpha):
    g = [rng.gammavariate(a, 1) for a in alpha]
    s = sum(g)
    return [x / s * 100 for x in g]


def monte_carlo(n=20000, seed=20261219, score_noise=0.75, conc=30):
    rng = random.Random(seed)
    alpha = [w / 100 * conc for w in WEIGHTS]
    wins = 0
    margins = []
    for _ in range(n):
        w = dirichlet(rng, alpha)
        a = [min(5, max(1, s + rng.uniform(-score_noise, score_noise))) for s in NIRMAAN]
        b = [min(5, max(1, s + rng.uniform(-score_noise, score_noise))) for s in COLLATERALLINE]
        d = total(a, w) - total(b, w)
        margins.append(d)
        wins += d > 0
    margins.sort()
    return wins / n, margins[int(0.05 * n)], margins[n // 2], margins[int(0.95 * n)]


if __name__ == "__main__":
    print(f"{'Criterion':<24}{'W%':>4}{'Nirmaan':>9}{'CollLine':>9}{'CL-A only':>10}")
    for c, w, a, b, c2 in zip(CRITERIA, WEIGHTS, NIRMAAN, COLLATERALLINE, COLLATERAL_A):
        print(f"{c:<24}{w:>4}{a:>9.1f}{b:>9.1f}{c2:>10.1f}")
    print(f"{'WEIGHTED TOTAL /100':<28}{total(NIRMAAN):>9.1f}{total(COLLATERALLINE):>9.1f}{total(COLLATERAL_A):>10.1f}")
    p, lo, med, hi = monte_carlo()
    print(f"\nMonte Carlo (20,000 draws; weights ~Dirichlet around base; each score +/-0.75 uniform noise)")
    print(f"P(Nirmaan > CollateralLine) = {p:.1%};  margin pts  5th={lo:.1f}  median={med:.1f}  95th={hi:.1f}")
    # what-if: remove the regulatory penalty entirely and boost CL innovation to Track-B level
    best_case_cl = [3.0, 3.0, 4.5, 4.0, 3.0, 4.0, 3.0, 3.5]
    print(f"Stress: CollateralLine if Track B were legally cleared (innov 4.5, reg 4.0): {total(best_case_cl):.1f} vs Nirmaan {total(NIRMAAN):.1f}")
    nir_bad = [4.0, 3.5, 2.5, 2.5, 2.0, 3.0, 2.5, 4.0]
    print(f"Stress: Nirmaan if field evidence is unfavourable (signif 3.5, econ 2.0, adoption 2.5...): {total(nir_bad):.1f} vs CollateralLine {total(COLLATERALLINE):.1f}")
