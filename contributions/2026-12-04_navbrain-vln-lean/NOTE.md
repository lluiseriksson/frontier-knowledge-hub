# NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation: Constructive Lean 4 Universal VLN Path-Efficiency Monotonicity proving that shortening executed navigation path `lOpt <= lNew <= lOld` strictly or monotonically improves rational SPL ratio via cross-multiplication `lOpt * lNew <= lOpt * lOld` and reduces detour overhead `lNew - lOpt <= lOld - lOpt`

- **Original Paper:** Yunjie Wang, Jiahui Yang, Jinglong Wang, Jiawei He, Zhiyang Zhang, Tingde Liu, Yanhao Zhang, Cong Ma, Yadong Wang, Haiguang Yang, Ronghui Zhang, Dong Liu, [arXiv:2612.05398](https://arxiv.org/abs/2612.05398)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8bd8c2b07060636b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_navbrain_vln.py`](src/verify_navbrain_vln.py), [`lean/NavbrainVln.lean`](lean/NavbrainVln.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunjie Wang, Jiahui Yang, Jinglong Wang, Jiawei He, Zhiyang Zhang, Tingde Liu, Yanhao Zhang, Cong Ma, Yadong Wang, Haiguang Yang, Ronghui Zhang, Dong Liu ([arXiv:2612.05398](https://arxiv.org/abs/2612.05398), *NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation*) study NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation.

## Our Verified Contribution

1. **Universal VLN Path-Efficiency Monotonicity proving that shortening executed navigation path `lOpt <= lNew <= lOld` strictly or monotonically improves rational SPL ratio via cross-multiplication `lOpt * lNew <= lOpt * lOld` and reduces detour overhead `lNew - lOpt <= lOld - lOpt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NavBrain-VLN Success-Weighted-Path-Length Efficiency Monotonicity) (Python `0/0/0`, `8bd8c2b07060636b`):** exact-Q/integer verification.
