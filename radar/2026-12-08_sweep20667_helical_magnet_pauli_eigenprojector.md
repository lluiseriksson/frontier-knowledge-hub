# Sweep #20667 — Orbital-Selective Control of Spin and Current Relaxation in Helical Magnets (`arXiv:2612.11243`, Cycle #2215)

- **Date:** 2026-12-08
- **Paper:** *Orbital-Selective Control of Spin and Current Relaxation in Helical Magnets*, `arXiv:2612.11243` (`Helical Magnet Spin & Current Relaxation (cond-mat.mes-hall)`)
- **Contribution:** [#18881 — `contributions/2026-12-08_helical_magnet_pauli_eigenprojector/NOTE.md`](../contributions/2026-12-08_helical_magnet_pauli_eigenprojector/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20697` | **Verifier SHA-256:** `e96f7b9bbec6e07c4c82d0f086edbd75ba46a2c2d15e1068c9ad889b8bac53d2`
- **Verification:** **CLEAN PASS** — `python -W error verify_helical_magnet_pauli_eigenprojector.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HelicalMagnetPauliEigenprojector.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q helical magnet exchange/SOC regimes confirming Bloch purity tr(rho^2) = 1 and relaxation ratio boundedness
- Formalized 20 Init-only Lean 4.36.0 theorems including relaxRatioSqSlack_exact, spinPurityNum_exact, and specGapSq_ge_jSq (ALL_ZERO_BAD)
