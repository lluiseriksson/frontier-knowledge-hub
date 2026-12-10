# Sweep #27768 — Bootstrapped Bayesian Method for the Pearson Correlation Test: B-FBST Approach (`arXiv:2612.09070`, Cycle #3087)

- **Date:** 2026-12-10
- **Paper:** *Bootstrapped Bayesian Method for the Pearson Correlation Test: B-FBST Approach*, `arXiv:2612.09070` (`Statistics Methodology (stat.ME)`)
- **Contribution:** [#24977 — `contributions/2026-12-10_pearson_fbst/NOTE.md`](../contributions/2026-12-10_pearson_fbst/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27673` | **Verifier SHA-256:** `005424e486f700d10c7bc88f78e33efef60886f1a822e8b13f77f792d9b2817d`
- **Verification:** **CLEAN PASS** — `python -W error verify_pearson_fbst.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BootstrappedPearsonFBST.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q statistical correlation suites confirming exact Lagrange defect equality, affine transformation invariance, and collinear r^2=1 / orthogonal r^2=0 limits
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_point_identity, pearson_cauchy_schwarz_two, and t_stat_cleared_identity (ALL_ZERO_BAD)
