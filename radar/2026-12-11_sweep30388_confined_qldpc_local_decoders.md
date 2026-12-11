# Sweep #30388 — Universal local decoders for confined quantum LDPC codes (`arXiv:2612.17305`, Cycle #3482)

- **Date:** 2026-12-11
- **Paper:** *Universal local decoders for confined quantum LDPC codes*, `arXiv:2612.17305` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27237 — `contributions/2026-12-11_confined_qldpc_local_decoders/NOTE.md`](../contributions/2026-12-11_confined_qldpc_local_decoders/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30293` | **Verifier SHA-256:** `7bb350d476e72a6da03cebf0ce96468ef00d2549787a52c627555aa80a1e8eba`
- **Verification:** **CLEAN PASS** — `python -W error verify_confined_qldpc_local_decoders.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConfinedQldpcLocalDecoders.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q qLDPC suites confirming HGP CSS commutation, sparse chain-map commutation H' P = B H, and lossless confinement c_* = 3 under eps <= 1/24
- Formalized 20 Init-only Lean 4.36.0 theorems including css_commutation_mod2_cancel, sparse_commute_residual_identity, and d_star_min_bounded (ALL_ZERO_BAD)
