# 3DGS Compression Framework: A Tutorial for the Curious (`arXiv:2612.09004`)

- **Cycle:** `#3118` | **Contrib:** `#25008` | **Sweep:** `#27799`
- **Opportunity ID:** `OPP-2026-12-10-27704`
- **Domain:** `Image/Video/Signal Processing & Multimedia (eess.IV; cs.MM; eess.SP)`
- **Python Verifier (`-W error`):** [`verify_gaussian_splat_ans.py`](./verify_gaussian_splat_ans.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=58d761ada9abcb9a41c1fa762e03717b4912e6ded64fff84a73229b7a66b9a74`
- **Lean 4.36.0 Module:** [`GaussianSplatANS.lean`](./GaussianSplatANS.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rANS LIFO encode-decode bijection, signed ZigZag Z <-> N bijection with parity separation, and b-bit uniform quantization MSE = Delta^2/12.

- Verified 3 exact-codec suites confirming multi-symbol rANS exact LIFO state recovery, ZigZag bijectivity on [-25, 25], and exact unit-quaternion & uniform MSE identities
- Formalized 20 Init-only Lean 4.36.0 theorems including rans_slot_range_div, rans_state_roundtrip, and quantizer_levels_pos (ALL_ZERO_BAD)
