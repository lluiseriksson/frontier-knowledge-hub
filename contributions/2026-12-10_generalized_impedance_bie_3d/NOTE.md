# A Boundary Integral Equation Formulation for Generalized Impedance Boundary Conditions in 3D (`arXiv:2612.08370`)

- **Cycle:** `#3334` | **Contrib:** `#25919` | **Sweep:** `#28905`
- **Opportunity ID:** `OPP-2026-12-10-28810`
- **Domain:** `Numerical Analysis (math.NA)`
- **Python Verifier (`-W error`):** [`verify_generalized_impedance_bie_3d.py`](./verify_generalized_impedance_bie_3d.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aea06d69d66e73e3d7f19490ecb94549fb7114ed347dc12c45fc7ee79f89e764`
- **Lean 4.36.0 Module:** [`GeneralizedImpedanceBie3d.lean`](./GeneralizedImpedanceBie3d.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact spherical-harmonic Calderon identity S_0 D'_0 = -1/4 I + D_0^2 across 8 modes l=0..7 (eq:cald), double-layer & normal single-layer jump gaps equal to density 6/5 (eq:Djump, eq:S'jump), and exact symbol invariant 4*(s*d' - d^2) = -1.

- Verified 3 exact-Q boundary-integral suites confirming Calderon spectral relation across 8 spherical modes and exterior-interior jump cancellations
- Formalized 20 Init-only Lean 4.36.0 theorems including spherical_calderon_polynomial, double_layer_jump_identity, and green_kernel_symm_dist (ALL_ZERO_BAD)
