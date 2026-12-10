# Bounded-degree graphs with nonnegative Ollivier-Ricci curvature have polynomial volume growth (`arXiv:2612.08697`)

- **Cycle:** `#3234` | **Contrib:** `#25489` | **Sweep:** `#28360`
- **Opportunity ID:** `OPP-2026-12-10-28265`
- **Domain:** `Differential Geometry / Combinatorics / Metric Geometry (math.DG; math.CO; math.MG)`
- **Python Verifier (`-W error`):** [`verify_ollivier_ricci_poly_growth.py`](./verify_ollivier_ricci_poly_growth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6fd7349c6af42f53c6fd8c8a386e7f7c17272a2e367bb76b66ecd85abf382d70`
- **Lean 4.36.0 Module:** [`OllivierRicciPolyGrowth.lean`](./OllivierRicciPolyGrowth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 1-Lipschitz outward-closure potential h_x(v) = f(v) - 1_{A_x}(v) lem:closure/lem:lip, Lin-Lu-Yau curvature Laplacian comparison on C_6 lem:comparison, and polynomial volume bound eq:main.

- Verified 3 exact-Q discrete-curvature suites confirming outward-closure 1-Lipschitz potential, exact C_6 curvature comparison Delta h(x) - Delta h(y) = 0, and polynomial ball bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including one_lipschitz_outward_closure, poly_growth_linear_d2, and nonneg_curvature_comparison (ALL_ZERO_BAD)
