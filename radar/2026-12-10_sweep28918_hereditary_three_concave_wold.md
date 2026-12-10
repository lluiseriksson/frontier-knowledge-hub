# Sweep #28918 — Hereditary Wold decompositions for expansive three-concave operators (`arXiv:2612.08316`, Cycle #3347)

- **Date:** 2026-12-10
- **Paper:** *Hereditary Wold decompositions for expansive three-concave operators*, `arXiv:2612.08316` (`Functional Analysis (math.FA)`)
- **Contribution:** [#25932 — `contributions/2026-12-10_hereditary_three_concave_wold/NOTE.md`](../contributions/2026-12-10_hereditary_three_concave_wold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28823` | **Verifier SHA-256:** `05040cc02fe5efc47121afe6fc6f559d038ef0a4a9f89f78a5fd3d837ae7beb0`
- **Verification:** **CLEAN PASS** — `python -W error verify_hereditary_three_concave_wold.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HereditaryThreeConcaveWold.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q operator-theory suites confirming vanishing 3rd-order forward differences, quadratic growth bounds, and Wold left-inverse invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including three_concave_binomial_bound, defect_square_le_linear, and quadratic_weight_identity (ALL_ZERO_BAD)
