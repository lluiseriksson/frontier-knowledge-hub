# A Variational Approach to Elastic Curve Optimization on Deforming Surfaces (`arXiv:2612.17216`)

- **Cycle:** `#3557` | **Contrib:** `#27672` | **Sweep:** `#30908`
- **Opportunity ID:** `OPP-2026-12-11-30368`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_elastic_curve_deforming_surface.py`](./verify_elastic_curve_deforming_surface.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=17e3109312eb0e80adb78635fa8473fadd0779d0d6ecae4717747bcfc7a0c528`
- **Lean 4.36.0 Module:** [`ElasticCurveDeformingSurface.lean`](./ElasticCurveDeformingSurface.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete SRVT elastic curve variational calculus on deforming surfaces (eq:discrete-energy, Grad1, L^2 trapezoidal quadrature): ds * sum w_i = 1, discrete integration-by-parts D_t^* adjoint identity, and Neumann graph-Laplacian zero divergence.

- Verified 3 exact-Q shape-optimization suites confirming trapezoidal normalization, exact discrete D_t / D_t^* summation by parts, and Grad1 conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including trapezoidal_weights_cleared_sum, adjoint_conservation_two_step, and laplacian_sum_three_points (ALL_ZERO_BAD)
