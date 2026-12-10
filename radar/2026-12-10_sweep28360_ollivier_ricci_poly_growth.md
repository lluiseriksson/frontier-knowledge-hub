# Sweep #28360 — Bounded-degree graphs with nonnegative Ollivier-Ricci curvature have polynomial volume growth (`arXiv:2612.08697`, Cycle #3234)

- **Date:** 2026-12-10
- **Paper:** *Bounded-degree graphs with nonnegative Ollivier-Ricci curvature have polynomial volume growth*, `arXiv:2612.08697` (`Differential Geometry / Combinatorics / Metric Geometry (math.DG; math.CO; math.MG)`)
- **Contribution:** [#25489 — `contributions/2026-12-10_ollivier_ricci_poly_growth/NOTE.md`](../contributions/2026-12-10_ollivier_ricci_poly_growth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28265` | **Verifier SHA-256:** `6fd7349c6af42f53c6fd8c8a386e7f7c17272a2e367bb76b66ecd85abf382d70`
- **Verification:** **CLEAN PASS** — `python -W error verify_ollivier_ricci_poly_growth.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OllivierRicciPolyGrowth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q discrete-curvature suites confirming outward-closure 1-Lipschitz potential, exact C_6 curvature comparison Delta h(x) - Delta h(y) = 0, and polynomial ball bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including one_lipschitz_outward_closure, poly_growth_linear_d2, and nonneg_curvature_comparison (ALL_ZERO_BAD)
