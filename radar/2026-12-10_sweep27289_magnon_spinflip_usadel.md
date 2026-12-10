# Sweep #27289 — Magnon-Driven Spin-Flip Transitions in a Ferromagnetic Insulator/Superconductor Hybrid (`arXiv:2612.09173`, Cycle #3053)

- **Date:** 2026-12-10
- **Paper:** *Magnon-Driven Spin-Flip Transitions in a Ferromagnetic Insulator/Superconductor Hybrid*, `arXiv:2612.09173` (`Condensed Matter & Superconductivity (cond-mat.supr-con)`)
- **Contribution:** [#24568 — `contributions/2026-12-10_magnon_spinflip_usadel/NOTE.md`](../contributions/2026-12-10_magnon_spinflip_usadel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27194` | **Verifier SHA-256:** `70ef6cc9b834decd340c34bd629cc3adf97a95b5e65adedf8cfeb344f31defa1`
- **Verification:** **CLEAN PASS** — `python -W error verify_magnon_usadel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MagnonSpinflipUsadel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q complex matrix & 3D vector suites covering Usadel Pauli normalization, Keldysh commutator trace vanishing, and LLG torque orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including usadel_pauli_diag_cleared, llg_torque_orthog, and matrix_commutator_trace_zero (ALL_ZERO_BAD)
