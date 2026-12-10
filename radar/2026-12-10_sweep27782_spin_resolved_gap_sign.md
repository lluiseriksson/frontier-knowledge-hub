# Sweep #27782 — Imaging the Superconducting Gap Sign via Spin-Resolved Tunneling around a Single Magnetic Atom (`arXiv:2612.09043`, Cycle #3101)

- **Date:** 2026-12-10
- **Paper:** *Imaging the Superconducting Gap Sign via Spin-Resolved Tunneling around a Single Magnetic Atom*, `arXiv:2612.09043` (`Superconductivity / Quantum Physics (cond-mat.supr-con; quant-ph)`)
- **Contribution:** [#24991 — `contributions/2026-12-10_spin_resolved_gap_sign/NOTE.md`](../contributions/2026-12-10_spin_resolved_gap_sign/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27687` | **Verifier SHA-256:** `11ff524e434f4ed5fb50ed6f66a2b00e44273137c7dff77839a6c138d8153ec9`
- **Verification:** **CLEAN PASS** — `python -W error verify_spin_resolved_gap_sign.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpinResolvedGapSign.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bogoliubov-Yu-Shiba-Rusinov suites confirming exact 4-channel spin-polarized LDOS reconstruction, gap-sign channel splitting, and particle-hole symmetry splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including walsh_recover_rho0, walsh_recover_rhocs, and gap_sign_splitting (ALL_ZERO_BAD)
