# Hereditary Wold decompositions for expansive three-concave operators (`arXiv:2612.08316`)

- **Cycle:** `#3347` | **Contrib:** `#25932` | **Sweep:** `#28918`
- **Opportunity ID:** `OPP-2026-12-10-28823`
- **Domain:** `Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_hereditary_three_concave_wold.py`](./verify_hereditary_three_concave_wold.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05040cc02fe5efc47121afe6fc6f559d038ef0a4a9f89f78a5fd3d837ae7beb0`
- **Lean 4.36.0 Module:** [`HereditaryThreeConcaveWold.lean`](./HereditaryThreeConcaveWold.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3-concave quadratic shift vanishing Delta^3 w_n = 0 and linear norm bound (1 + n/(m-1)) across m in {2,3,4} (eq21, eq22), contraction defect inequality <D^2 k, k> = 3 <= 9 = <D k, k> (eq26), and Wold left-inverse P M^n L^n k = k (eq23).

- Verified 3 exact-Q operator-theory suites confirming vanishing 3rd-order forward differences, quadratic growth bounds, and Wold left-inverse invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including three_concave_binomial_bound, defect_square_le_linear, and quadratic_weight_identity (ALL_ZERO_BAD)
