# Global strong well-posedness for large data of the 2D compressible primitive equations (`arXiv:2612.08433`)

- **Cycle:** `#3313` | **Contrib:** `#25898` | **Sweep:** `#28884`
- **Opportunity ID:** `OPP-2026-12-10-28789`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_compressible_primitive_2d.py`](./verify_compressible_primitive_2d.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=350fcb19e8f66fa2d1a6673590c291d45444c51c1788c168259290221ba631cb`
- **Lean 4.36.0 Module:** [`CompressiblePrimitive2d.lean`](./CompressiblePrimitive2d.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies barotropic/baroclinic splitting v_bar + v_tilde with exact L2 Pythagorean energy identity sum v^2 = sum v_bar^2 + sum v_tilde^2 = 18 (eq:w), vertical flux cancellation w(0) = w(1) = 0 (eq:bc), and adiabatic pressure monotonicity xi^3.

- Verified 3 exact-Q fluid PDE suites confirming vertical mean/oscillation Pythagorean orthogonality 18, zero top/bottom flux cancellation, and cubic pressure monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_vertical_two, barotropic_mean_residual_zero, and pressure_cube_monotone (ALL_ZERO_BAD)
