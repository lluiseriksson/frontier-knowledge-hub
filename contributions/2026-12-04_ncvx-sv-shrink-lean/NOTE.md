# Nonconvex Singular-Value Shrinkage for Low-Rank Image Denoising: Global Linear Convergence and Oracle Error Bounds: Constructive Lean 4 Universal Singular-Value Shrinkage Contraction & Rank-Support Law proving truncated singular-value shrinkage `s - tau` in `Nat` satisfies contraction `s - tau <= s`, monotonicity `s1 <= s2 -> s1 - tau <= s2 - tau`, and exact noise-suppression equivalence `s - tau = 0 ↔ s <= tau`

- **Original Paper:** Wenbin Wang, Jun Zhang, Yixin Yan, Zepeng Zhang, Peng Qiu, Hanqi Feng, Qiaochu Xing, Yuan Gao, Xin Jin, Barnabas Poczos, Li Erran Li, Wenjun Zeng, [arXiv:2612.06100](https://arxiv.org/abs/2612.06100)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`09e5f0b033e39a6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ncvx_sv_shrink.py`](src/verify_ncvx_sv_shrink.py), [`lean/NcvxSvShrink.lean`](lean/NcvxSvShrink.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenbin Wang, Jun Zhang, Yixin Yan, Zepeng Zhang, Peng Qiu, Hanqi Feng, Qiaochu Xing, Yuan Gao, Xin Jin, Barnabas Poczos, Li Erran Li, Wenjun Zeng ([arXiv:2612.06100](https://arxiv.org/abs/2612.06100), *Nonconvex Singular-Value Shrinkage for Low-Rank Image Denoising: Global Linear Convergence and Oracle Error Bounds*) study Nonconvex Singular-Value Shrinkage for Low-Rank Image Denoising: Global Linear Convergence and Oracle Error Bounds.

## Our Verified Contribution

1. **Universal Singular-Value Shrinkage Contraction & Rank-Support Law proving truncated singular-value shrinkage `s - tau` in `Nat` satisfies contraction `s - tau <= s`, monotonicity `s1 <= s2 -> s1 - tau <= s2 - tau`, and exact noise-suppression equivalence `s - tau = 0 ↔ s <= tau` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nonconvex Singular-Value Shrinkage Contraction & Exact Zero-Support Law) (Python `0/0/0`, `09e5f0b033e39a6a`):** exact-Q/integer verification.
