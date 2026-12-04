# Adaptive Synchronous Text Stream Refinement via Monotonic Latency-Aware Training: Constructive Lean 4 Universal Monotonic-Prefix Stream Invariant proving monotonically non-decreasing committed output prefix lengths `c1 <= c2 <= c3 <= nSrc` enforce zero-rollback progress `c1 <= c3` and bounded pending buffer `nSrc - c3 <= nSrc - c1`

- **Original Paper:** Khanh Le, Kiet Anh Hoang, Bao Nguyen, Duy Vo, Dung Vo, Thai Tran, Edward Nguyen, Danh Vo, Vu Le, Mai Nguyen, Khoa D. Doan, [arXiv:2612.05245](https://arxiv.org/abs/2612.05245)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`011d409f019f6841`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sync_txt_stream.py`](src/verify_sync_txt_stream.py), [`lean/SyncTxtStream.lean`](lean/SyncTxtStream.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Khanh Le, Kiet Anh Hoang, Bao Nguyen, Duy Vo, Dung Vo, Thai Tran, Edward Nguyen, Danh Vo, Vu Le, Mai Nguyen, Khoa D. Doan ([arXiv:2612.05245](https://arxiv.org/abs/2612.05245), *Adaptive Synchronous Text Stream Refinement via Monotonic Latency-Aware Training*) study Adaptive Synchronous Text Stream Refinement via Monotonic Latency-Aware Training.

## Our Verified Contribution

1. **Universal Monotonic-Prefix Stream Invariant proving monotonically non-decreasing committed output prefix lengths `c1 <= c2 <= c3 <= nSrc` enforce zero-rollback progress `c1 <= c3` and bounded pending buffer `nSrc - c3 <= nSrc - c1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive Synchronous Text-Stream Monotonic Commit-Prefix Invariant) (Python `0/0/0`, `011d409f019f6841`):** exact-Q/integer verification.
