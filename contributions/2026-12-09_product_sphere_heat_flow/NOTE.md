# Sequential tangent-plane finite element method for coupled stochastic heat flows with competitive interactions and L^2 constraints (`arXiv:2612.10483`)

- **Cycle:** `#2560` | **Contrib:** `#21450` | **Sweep:** `#23681`
- **Opportunity ID:** `OPP-2026-12-09-23586`
- **Domain:** `Geometric PDEs, Product-Sphere Heat Flows & FEM Energy Dissipation (math.NA, math.AP)`
- **Python Verifier (`-W error`):** [`verify_product_sphere_heat_flow.py`](./verify_product_sphere_heat_flow.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aeee76494d9da9473e8914e085303227273573ec08ff5a7a8233ffbf291fd882`
- **Lean 4.36.0 Module:** [`lean/ProductSphereHeatFlow.lean`](./lean/ProductSphereHeatFlow.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sphere tangent projection orthogonality <P_u(v), u>=0, competitive quartic interaction energy E(u)>=0, and negative dissipation.

- Verified 3 exact-Q tangent-plane orthogonal projection, coupled sphere energy positivity, and discrete energy dissipation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including tangent_proj_ortho_unit, coupled_energy_nonneg, and diss_neg_nonpos (ALL_ZERO_BAD)
