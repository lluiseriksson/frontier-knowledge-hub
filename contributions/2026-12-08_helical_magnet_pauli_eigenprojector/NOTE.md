# Orbital-Selective Control of Spin and Current Relaxation in Helical Magnets (`arXiv:2612.11243`)

- **Cycle:** `#2215` | **Contrib:** `#18881` | **Sweep:** `#20667`
- **Opportunity ID:** `OPP-2026-12-08-20697`
- **Domain:** `Helical Magnet Spin & Current Relaxation (cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_helical_magnet_pauli_eigenprojector.py`](./verify_helical_magnet_pauli_eigenprojector.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e96f7b9bbec6e07c4c82d0f086edbd75ba46a2c2d15e1068c9ad889b8bac53d2`
- **Lean 4.36.0 Module:** [`lean/HelicalMagnetPauliEigenprojector.lean`](./lean/HelicalMagnetPauliEigenprojector.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies helical magnet 2x2 Pauli eigenprojector purity Tr(rho^2) = 1 and spin relaxation ratio J^2 / (J^2 + g^2) <= 1.

- Verified 3 exact-Q helical magnet exchange/SOC regimes confirming Bloch purity tr(rho^2) = 1 and relaxation ratio boundedness
- Formalized 20 Init-only Lean 4.36.0 theorems including relaxRatioSqSlack_exact, spinPurityNum_exact, and specGapSq_ge_jSq (ALL_ZERO_BAD)
