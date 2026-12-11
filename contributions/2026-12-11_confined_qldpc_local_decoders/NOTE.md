# Universal local decoders for confined quantum LDPC codes (`arXiv:2612.17305`)

- **Cycle:** `#3482` | **Contrib:** `#27237` | **Sweep:** `#30388`
- **Opportunity ID:** `OPP-2026-12-11-30293`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_confined_qldpc_local_decoders.py`](./verify_confined_qldpc_local_decoders.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7bb350d476e72a6da03cebf0ce96468ef00d2549787a52c627555aa80a1e8eba`
- **Lean 4.36.0 Module:** [`ConfinedQldpcLocalDecoders.lean`](./ConfinedQldpcLocalDecoders.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hypergraph-product CSS orthogonality H_X H_Z^T == 0 (mod 2) on finite 13-qubit repetition HGP code, exact sparse mapping chain commutation H' P = B H (eq:sparse-commute) & linear confinement threshold eps <= 1/24 (margin 1/6, c_* = 3) with O(n) bounded local descent.

- Verified 3 exact-Q qLDPC suites confirming HGP CSS commutation, sparse chain-map commutation H' P = B H, and lossless confinement c_* = 3 under eps <= 1/24
- Formalized 20 Init-only Lean 4.36.0 theorems including css_commutation_mod2_cancel, sparse_commute_residual_identity, and d_star_min_bounded (ALL_ZERO_BAD)
