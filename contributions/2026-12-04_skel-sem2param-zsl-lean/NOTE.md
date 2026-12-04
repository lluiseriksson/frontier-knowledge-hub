# Beyond Feature Space: Semantic-to-Parameter Generation for Zero-Shot Skeleton-based Action Recognition: Constructive Lean 4 Universal zero-shot classifier generation proving synthesizing classifier weights of dimension `D` for `U` unseen action classes alongside `S` seen classes scales total classifier parameters additively (`(S + U) * D = S * D + U * D`)

- **Original Paper:** Jianan Li, Shaoxin Wu, Yangtao Zhou, Zhifu Zhao, Hua Chu, Zhongkai Xie, [arXiv:2612.01155](https://arxiv.org/abs/2612.01155)
- **Date (UTC):** 2026-12-04T09:45:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1a8bf2d9a5c0df6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_skel_sem2param_zsl.py`](src/verify_skel_sem2param_zsl.py), [`lean/SkelSem2paramZsl.lean`](lean/SkelSem2paramZsl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianan Li, Shaoxin Wu, Yangtao Zhou, Zhifu Zhao, Hua Chu, Zhongkai Xie ([arXiv:2612.01155](https://arxiv.org/abs/2612.01155), *Beyond Feature Space: Semantic-to-Parameter Generation for Zero-Shot Skeleton-based Action Recognition*) study Beyond Feature Space: Semantic-to-Parameter Generation for Zero-Shot Skeleton-based Action Recognition.

## Our Verified Contribution

1. **Universal zero-shot classifier generation proving synthesizing classifier weights of dimension `D` for `U` unseen action classes alongside `S` seen classes scales total classifier parameters additively (`(S + U) * D = S * D + U * D`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Zero-Shot Skeleton Action Semantic-to-Parameter Weight-Count Identity) (Python `0/0/0`, `a1a8bf2d9a5c0df6`):** exact-Q/integer verification.
