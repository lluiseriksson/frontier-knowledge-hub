# Mpemba-like acceleration of superradiant relaxation in cavity QED (`arXiv:2612.11362`)

- **Cycle:** `#2165` | **Contrib:** `#18831` | **Sweep:** `#20617`
- **Opportunity ID:** `OPP-2026-12-08-20647`
- **Domain:** `Cavity QED Superradiance & Quantum Mpemba Effect (cond-mat.quant-gas, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_mpemba_superradiant_lindblad_decay.py`](./verify_mpemba_superradiant_lindblad_decay.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1c49655729b0969eee20bdcce0ea731e9187b8d7cf5b4bd209bbace84c1701f7`
- **Lean 4.36.0 Module:** [`lean/MpembaSuperradiantLindbladDecay.lean`](./lean/MpembaSuperradiantLindbladDecay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Dicke cavity photon-loss Lindblad trace conservation Tr(D[a] rho) = 0 and Mpemba eigenvalue spectral gap ratio |lambda_2| / |lambda_1| > 1.

- Verified 3 exact-Q Fock-truncated Dicke Lindblad master equations with exact zero diagonal drift and spectral gap acceleration
- Formalized 20 Init-only Lean 4.36.0 theorems including dissTrace3_zero, mpembaGap_add_chain, and commDiag_anti (ALL_ZERO_BAD)
