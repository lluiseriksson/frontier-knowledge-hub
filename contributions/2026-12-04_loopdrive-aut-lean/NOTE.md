# LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers: Constructive Lean 4 Universal Looped-Depth Parameter Savings proving looping one shared transformer block (`1 <= p`) for `k >= 2` effective depth passes strictly uses fewer weights than an unrolled stack `p < k * p` with exact savings `(k - 1) * p`

- **Original Paper:** Haodi Weng, Bohan Li, Tong Zhao, Dongcheng Luo, Zhenxin Diao, Xiwu Chen, Feiyang Tan, Hangning Zhou, Hao Zhao, [arXiv:2612.06316](https://arxiv.org/abs/2612.06316)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`764992854e339574`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loopdrive_aut.py`](src/verify_loopdrive_aut.py), [`lean/LoopdriveAut.lean`](lean/LoopdriveAut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haodi Weng, Bohan Li, Tong Zhao, Dongcheng Luo, Zhenxin Diao, Xiwu Chen, Feiyang Tan, Hangning Zhou, Hao Zhao ([arXiv:2612.06316](https://arxiv.org/abs/2612.06316), *LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers*) study LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers.

## Our Verified Contribution

1. **Universal Looped-Depth Parameter Savings proving looping one shared transformer block (`1 <= p`) for `k >= 2` effective depth passes strictly uses fewer weights than an unrolled stack `p < k * p` with exact savings `(k - 1) * p` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoopDrive Selectively Looped Transformer Parameter-Reuse Savings) (Python `0/0/0`, `764992854e339574`):** exact-Q/integer verification.
