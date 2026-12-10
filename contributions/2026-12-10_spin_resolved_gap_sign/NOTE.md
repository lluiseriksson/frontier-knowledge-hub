# Imaging the Superconducting Gap Sign via Spin-Resolved Tunneling around a Single Magnetic Atom (`arXiv:2612.09043`)

- **Cycle:** `#3101` | **Contrib:** `#24991` | **Sweep:** `#27782`
- **Opportunity ID:** `OPP-2026-12-10-27687`
- **Domain:** `Superconductivity / Quantum Physics (cond-mat.supr-con; quant-ph)`
- **Python Verifier (`-W error`):** [`verify_spin_resolved_gap_sign.py`](./verify_spin_resolved_gap_sign.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=11ff524e434f4ed5fb50ed6f66a2b00e44273137c7dff77839a6c138d8153ec9`
- **Lean 4.36.0 Module:** [`SpinResolvedGapSign.lean`](./SpinResolvedGapSign.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4-channel Walsh/Hadamard spin-energy LDOS inversion eq:channels/eq:parity, s_+- vs s_++ gap-sign swap eq:numerators, and particle-hole even/odd decomposition S-eq:heho.

- Verified 3 exact-Q Bogoliubov-Yu-Shiba-Rusinov suites confirming exact 4-channel spin-polarized LDOS reconstruction, gap-sign channel splitting, and particle-hole symmetry splitting
- Formalized 20 Init-only Lean 4.36.0 theorems including walsh_recover_rho0, walsh_recover_rhocs, and gap_sign_splitting (ALL_ZERO_BAD)
