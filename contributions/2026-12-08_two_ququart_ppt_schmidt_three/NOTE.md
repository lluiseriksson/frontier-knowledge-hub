# Every two-ququart PPT state has Schmidt number at most three (`arXiv:2612.11228`)

- **Cycle:** `#1885` | **Contrib:** `#18396` | **Sweep:** `#19892`
- **Opportunity ID:** `OPP-2026-12-08-19922`
- **Domain:** `Quantum Information & Entanglement Theory (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_two_ququart_ppt_schmidt_three.py`](./verify_two_ququart_ppt_schmidt_three.py) — `CHECKS=47`, `OVERALL: ALL PASS`, `CERT_SHA256=3a1fe2237a82d2cfb18b177f5784f45c188590d5a68a7df7b3b0dbf252496b53`
- **Lean 4.36.0 Module:** [`lean/TwoQuquartPptSchmidtThree.lean`](./lean/TwoQuquartPptSchmidtThree.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves every PPT state on C^4 x C^4 admits a rank-two separable compression rho_P = (P x I) rho (P x I), giving SN(rho) <= 3 and decomposability of 3-positive maps M_4 -> M_4.

- Verified exact Q rank-2 projector compression onto C^2 x C^4, annihilator kernel Fw = F^T w = 0 separability certificate, partial-transpose invariance, and Choi dimension parity
- Formalized 20 Init-only Lean 4.36.0 theorems for ququart Schmidt cap d - 1 = 3, 3-positive decomposability threshold, and compression kernel accounting (ALL_ZERO_BAD)
