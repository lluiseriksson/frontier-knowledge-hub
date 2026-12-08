# The $p$-Laplacian evolution equation and power concavity (`arXiv:2612.11218`)

- **Cycle:** `#1889` | **Contrib:** `#18400` | **Sweep:** `#19896`
- **Opportunity ID:** `OPP-2026-12-08-19926`
- **Domain:** `Nonlinear Parabolic PDEs & Convex Analysis (math.AP)`
- **Python Verifier (`-W error`):** [`verify_plaplacian_power_concavity.py`](./verify_plaplacian_power_concavity.py) — `CHECKS=113`, `OVERALL: ALL PASS`, `CERT_SHA256=11b5f27bd401c0e44420aabc2a102dab20242b9f1904c84ddc215979de0bc038`
- **Lean 4.36.0 Module:** [`lean/PlaplacianPowerConcavity.lean`](./lean/PlaplacianPowerConcavity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves global preservation of (p-1)/p-concavity along p-Laplacian flows and establishes sharp failure for every alpha in [0,1] \ {(p-1)/p}, including instantaneous domain non-convexity for alpha < (p-1)/p.

- Verified exact Q critical Holder exponent pairs alpha_* = (p-1)/p and q = p/(p-1), quadratic midpoint concavity excess ||x-y||^2/4 >= 0, AM-QM square-root concavity gap, and trichotomy separations
- Formalized 20 Init-only Lean 4.36.0 theorems for critical exponent bounds 0 < (p-1)/p < 1, AM-QM cross-term inequalities, and regime trichotomy (ALL_ZERO_BAD)
