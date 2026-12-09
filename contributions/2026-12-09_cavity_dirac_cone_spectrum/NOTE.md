# Cavity-mediated nonlocality collapses Dirac cones without symmetry breaking (`arXiv:2612.11005`)

- **Cycle:** `#2325` | **Contrib:** `#19671` | **Sweep:** `#21667`
- **Opportunity ID:** `OPP-2026-12-09-21697`
- **Domain:** `Cavity QED Chiral Dirac Cones (cond-mat.mes-hall, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_cavity_dirac_cone_spectrum.py`](./verify_cavity_dirac_cone_spectrum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c4720b13b3a88f070c62d35846cfe15a44a7c377091846474df0dbb553b9e569`
- **Lean 4.36.0 Module:** [`lean/CavityDiracConeSpectrum.lean`](./lean/CavityDiracConeSpectrum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies chiral Hartree-Fock Dirac cone dispersion E^2 = d_x^2 + d_y^2, gap collapse iff d_x = d_y = 0, and Brahmagupta-Dirac multiplicative norm identity.

- Verified 3 exact-Q HF chiral Dirac Hamiltonians confirming gapless node condition E^2 = 0 iff dx = dy = 0
- Formalized 20 Init-only Lean 4.36.0 theorems including diracSq_zero_iff, diracSq_sum_identity, and diracSq_am_bound (ALL_ZERO_BAD)
