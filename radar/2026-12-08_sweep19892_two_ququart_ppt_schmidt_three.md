# Sweep #19892 — Every two-ququart PPT state has Schmidt number at most three (`arXiv:2612.11228`, Cycle #1885)

- **Date:** 2026-12-08
- **Paper:** *Every two-ququart PPT state has Schmidt number at most three*, `arXiv:2612.11228` (`Quantum Information & Entanglement Theory (quant-ph)`)
- **Contribution:** [#18396 — `contributions/2026-12-08_two_ququart_ppt_schmidt_three/NOTE.md`](../contributions/2026-12-08_two_ququart_ppt_schmidt_three/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19922` | **Verifier SHA-256:** `3a1fe2237a82d2cfb18b177f5784f45c188590d5a68a7df7b3b0dbf252496b53`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_ququart_ppt_schmidt_three.py` -> `CHECKS=47`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoQuquartPptSchmidtThree.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q rank-2 projector compression onto C^2 x C^4, annihilator kernel Fw = F^T w = 0 separability certificate, partial-transpose invariance, and Choi dimension parity
- Formalized 20 Init-only Lean 4.36.0 theorems for ququart Schmidt cap d - 1 = 3, 3-positive decomposability threshold, and compression kernel accounting (ALL_ZERO_BAD)
