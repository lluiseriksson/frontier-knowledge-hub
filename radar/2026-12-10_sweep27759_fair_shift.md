# Sweep #27759 — Fair Image Classifiers Under Unknown Distribution Shifts (`arXiv:2612.09088`, Cycle #3078)

- **Date:** 2026-12-10
- **Paper:** *Fair Image Classifiers Under Unknown Distribution Shifts*, `arXiv:2612.09088` (`Computer Vision & Fairness ML (cs.CV)`)
- **Contribution:** [#24968 — `contributions/2026-12-10_fair_shift/NOTE.md`](../contributions/2026-12-10_fair_shift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27664` | **Verifier SHA-256:** `437bfd15f60b7c267fc3c1ff4104c3ecc5e6cbd4dbb82acd073b85b5144bc77e`
- **Verification:** **CLEAN PASS** — `python -W error verify_fair_shift.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FairShiftClassifiers.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q algorithmic fairness suites confirming binary identity Delta_EOD = 2*Delta_EO, convex interpolation optimality, and Pareto non-dominated model selection
- Formalized 20 Init-only Lean 4.36.0 theorems including eo_le_eod_summand, weighted_frechet_objective_nonneg, and pareto_nondominated_trans (ALL_ZERO_BAD)
