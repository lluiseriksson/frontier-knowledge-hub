# Finite and compactly supported mixtures of multivariate logistic laws (`arXiv:2612.10568`)

- **Cycle:** `#2533` | **Contrib:** `#21423` | **Sweep:** `#23654`
- **Opportunity ID:** `OPP-2026-12-09-23559`
- **Domain:** `Multivariate Logistic Mixtures, Analytic Zero Sets & Identifiability (math.PR, cs.IT)`
- **Python Verifier (`-W error`):** [`verify_multivariate_logistic_mixtures.py`](./verify_multivariate_logistic_mixtures.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ada3f3adbf2ed6bb47a35bf80be13d36d639854d65f41b29f473bad399594233`
- **Lean 4.36.0 Module:** [`lean/MultivariateLogisticMixtures.lean`](./lean/MultivariateLogisticMixtures.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies logistic denominator slice D(z,x') >= C(x') >= 1, mixture convex hull envelope, and complex pole spacing gap 2*pi/b1.

- Verified 3 exact-Q logistic survival denominator, finite mixture convex hull, and imaginary zero-lattice spacing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including logi_denom_ge_one, odd_pole_gap, and mix_sum_monotone (ALL_ZERO_BAD)
