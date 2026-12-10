# Fair Image Classifiers Under Unknown Distribution Shifts (`arXiv:2612.09088`)

- **Cycle:** `#3078` | **Contrib:** `#24968` | **Sweep:** `#27759`
- **Opportunity ID:** `OPP-2026-12-10-27664`
- **Domain:** `Computer Vision & Fairness ML (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_fair_shift.py`](./verify_fair_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=437bfd15f60b7c267fc3c1ff4104c3ecc5e6cbd4dbb82acd073b85b5144bc77e`
- **Lean 4.36.0 Module:** [`FairShiftClassifiers.lean`](./FairShiftClassifiers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Equal Opportunity vs Equalized Odds ordering Delta_EO^(w) <= Delta_EOD^(w) eq:2/eq:3, weighted Frechet quadratic convexity eq:frechet_mean_definition, and Pareto frontier filtering eq:7.

- Verified 3 exact-Q algorithmic fairness suites confirming binary identity Delta_EOD = 2*Delta_EO, convex interpolation optimality, and Pareto non-dominated model selection
- Formalized 20 Init-only Lean 4.36.0 theorems including eo_le_eod_summand, weighted_frechet_objective_nonneg, and pareto_nondominated_trans (ALL_ZERO_BAD)
