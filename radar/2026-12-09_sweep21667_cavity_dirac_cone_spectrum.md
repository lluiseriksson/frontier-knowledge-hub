# Sweep #21667 — Cavity-mediated nonlocality collapses Dirac cones without symmetry breaking (`arXiv:2612.11005`, Cycle #2325)

- **Date:** 2026-12-09
- **Paper:** *Cavity-mediated nonlocality collapses Dirac cones without symmetry breaking*, `arXiv:2612.11005` (`Cavity QED Chiral Dirac Cones (cond-mat.mes-hall, quant-ph)`)
- **Contribution:** [#19671 — `contributions/2026-12-09_cavity_dirac_cone_spectrum/NOTE.md`](../contributions/2026-12-09_cavity_dirac_cone_spectrum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21697` | **Verifier SHA-256:** `c4720b13b3a88f070c62d35846cfe15a44a7c377091846474df0dbb553b9e569`
- **Verification:** **CLEAN PASS** — `python -W error verify_cavity_dirac_cone_spectrum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CavityDiracConeSpectrum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q HF chiral Dirac Hamiltonians confirming gapless node condition E^2 = 0 iff dx = dy = 0
- Formalized 20 Init-only Lean 4.36.0 theorems including diracSq_zero_iff, diracSq_sum_identity, and diracSq_am_bound (ALL_ZERO_BAD)
