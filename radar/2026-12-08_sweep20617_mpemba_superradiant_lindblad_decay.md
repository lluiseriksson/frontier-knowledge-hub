# Sweep #20617 — Mpemba-like acceleration of superradiant relaxation in cavity QED (`arXiv:2612.11362`, Cycle #2165)

- **Date:** 2026-12-08
- **Paper:** *Mpemba-like acceleration of superradiant relaxation in cavity QED*, `arXiv:2612.11362` (`Cavity QED Superradiance & Quantum Mpemba Effect (cond-mat.quant-gas, quant-ph)`)
- **Contribution:** [#18831 — `contributions/2026-12-08_mpemba_superradiant_lindblad_decay/NOTE.md`](../contributions/2026-12-08_mpemba_superradiant_lindblad_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20647` | **Verifier SHA-256:** `1c49655729b0969eee20bdcce0ea731e9187b8d7cf5b4bd209bbace84c1701f7`
- **Verification:** **CLEAN PASS** — `python -W error verify_mpemba_superradiant_lindblad_decay.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MpembaSuperradiantLindbladDecay.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Fock-truncated Dicke Lindblad master equations with exact zero diagonal drift and spectral gap acceleration
- Formalized 20 Init-only Lean 4.36.0 theorems including dissTrace3_zero, mpembaGap_add_chain, and commDiag_anti (ALL_ZERO_BAD)
