# Arbitrary dimension drop of self-conformal attractors on the line (`arXiv:2612.09661`)

- **Cycle:** `#2863` | **Contrib:** `#23253` | **Sweep:** `#25764`
- **Opportunity ID:** `OPP-2026-12-10-25669`
- **Domain:** `Dynamical Systems & Fractal Geometry, Self-Conformal IFS (math.DS)`
- **Python Verifier (`-W error`):** [`verify_self_conformal_drop.py`](./verify_self_conformal_drop.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fe09fb75183f6801efe0a4e143ac6de2a9089756fcaca86bc2d1f18610806995`
- **Lean 4.36.0 Module:** [`SelfConformalDimDrop.lean`](./SelfConformalDimDrop.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact binomial pressure perturbation tail (N+B)^k - N^k, rational witness M*(r_v/D)^2 = 5/4 > 1 vs upper pressure < 1, and uniform c_min < c_max < 1 brackets.

- Verified 3 exact-Q suites covering eq:wordChoice amplification, binomial eq:pressureUpper bounds across k=1..4, and power contraction gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including pressure_budget_iff, binomial_k2_split, and contraction_pow_monotone (ALL_ZERO_BAD)
