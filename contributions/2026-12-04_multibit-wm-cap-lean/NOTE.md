# Bit Accuracy is not Enough: Revisiting User Capacity of Multi-bit Watermarks: Constructive Lean 4 Universal Disjoint-Ball User-Capacity Monotonicity proving that when `u` users with decoding-ball volume `b` pack into codeword space `u * b <= S`, enlarging codeword space `S <= S'` or tightening ball volume `b' <= b` preserves valid packing `u * b' <= S'`

- **Original Paper:** Xiao Ren, Zhikun Zhang, Linkang Du, Yunjun Gao, Min Chen, [arXiv:2612.05028](https://arxiv.org/abs/2612.05028)
- **Date (UTC):** 2026-12-04T19:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b3f4a42f9eb118e5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_multibit_wm_cap.py`](src/verify_multibit_wm_cap.py), [`lean/MultibitWmCap.lean`](lean/MultibitWmCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiao Ren, Zhikun Zhang, Linkang Du, Yunjun Gao, Min Chen ([arXiv:2612.05028](https://arxiv.org/abs/2612.05028), *Bit Accuracy is not Enough: Revisiting User Capacity of Multi-bit Watermarks*) study Bit Accuracy is not Enough: Revisiting User Capacity of Multi-bit Watermarks.

## Our Verified Contribution

1. **Universal Disjoint-Ball User-Capacity Monotonicity proving that when `u` users with decoding-ball volume `b` pack into codeword space `u * b <= S`, enlarging codeword space `S <= S'` or tightening ball volume `b' <= b` preserves valid packing `u * b' <= S'` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Bit Watermark User-Capacity Disjoint Decoding-Ball Packing Bound) (Python `0/0/0`, `b3f4a42f9eb118e5`):** exact-Q/integer verification.
