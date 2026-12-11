# Inverse electromagnetic scattering in chiral media: shape reconstruction, junction localization and impedance identification (`arXiv:2612.17233`)

- **Cycle:** `#3541` | **Contrib:** `#27656` | **Sweep:** `#30892`
- **Opportunity ID:** `OPP-2026-12-11-30352`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_chiral_inverse_scattering_impedance.py`](./verify_chiral_inverse_scattering_impedance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0c5082ae85437c90e6e7b55e5397389881f6c62ab9b80853f1244e36f4141c2b`
- **Lean 4.36.0 Module:** [`ChiralInverseScatteringImpedance.lean`](./ChiralInverseScatteringImpedance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bohren-decomposed chiral Maxwell inverse scattering identities: det(Lambda_s) = 4 for z * zi = 1, Beltrami L/R polarization expansion ((z+zi)ul + (zi-z)ur)*pl + ((zi-z)ul + (z+zi)ur)*pr, and normal-trace coercivity z + 1/z >= 2.

- Verified 3 exact-Q chiral PDE suites confirming impedance matrix determinant 4, Beltrami-Bohren boundary bilinear form, and coercivity trace bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including impedance_matrix_det_identity, bv_impedance_expanded_identity, and impedance_trace_cleared_ge_two (ALL_ZERO_BAD)
