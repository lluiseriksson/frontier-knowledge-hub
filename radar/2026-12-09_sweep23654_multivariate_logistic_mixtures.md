# Sweep #23654 — Finite and compactly supported mixtures of multivariate logistic laws (`arXiv:2612.10568`, Cycle #2533)

- **Date:** 2026-12-09
- **Paper:** *Finite and compactly supported mixtures of multivariate logistic laws*, `arXiv:2612.10568` (`Multivariate Logistic Mixtures, Analytic Zero Sets & Identifiability (math.PR, cs.IT)`)
- **Contribution:** [#21423 — `contributions/2026-12-09_multivariate_logistic_mixtures/NOTE.md`](../contributions/2026-12-09_multivariate_logistic_mixtures/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23559` | **Verifier SHA-256:** `ada3f3adbf2ed6bb47a35bf80be13d36d639854d65f41b29f473bad399594233`
- **Verification:** **CLEAN PASS** — `python -W error verify_multivariate_logistic_mixtures.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultivariateLogisticMixtures.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q logistic survival denominator, finite mixture convex hull, and imaginary zero-lattice spacing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including logi_denom_ge_one, odd_pole_gap, and mix_sum_monotone (ALL_ZERO_BAD)
