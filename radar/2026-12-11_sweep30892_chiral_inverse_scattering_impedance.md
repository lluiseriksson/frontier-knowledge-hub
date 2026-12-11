# Sweep #30892 — Inverse electromagnetic scattering in chiral media: shape reconstruction, junction localization and impedance identification (`arXiv:2612.17233`, Cycle #3541)

- **Date:** 2026-12-11
- **Paper:** *Inverse electromagnetic scattering in chiral media: shape reconstruction, junction localization and impedance identification*, `arXiv:2612.17233` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#27656 — `contributions/2026-12-11_chiral_inverse_scattering_impedance/NOTE.md`](../contributions/2026-12-11_chiral_inverse_scattering_impedance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30352` | **Verifier SHA-256:** `0c5082ae85437c90e6e7b55e5397389881f6c62ab9b80853f1244e36f4141c2b`
- **Verification:** **CLEAN PASS** — `python -W error verify_chiral_inverse_scattering_impedance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ChiralInverseScatteringImpedance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q chiral PDE suites confirming impedance matrix determinant 4, Beltrami-Bohren boundary bilinear form, and coercivity trace bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including impedance_matrix_det_identity, bv_impedance_expanded_identity, and impedance_trace_cleared_ge_two (ALL_ZERO_BAD)
