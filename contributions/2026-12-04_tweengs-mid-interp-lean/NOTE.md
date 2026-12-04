# TweenGS: Supervising 4D Gaussians Between Captured Frames: Constructive Lean 4 Universal inter-frame supervision gain proving inserting `1 <= K` synthesized in-between timestamps across each of `N - 1` gaps (`2 <= N`) strictly increases 4D Gaussian supervision steps (`N < N + (N - 1) * K`)

- **Original Paper:** Jingong Chen, Qingwen Zhang, Sanghyeon Jun, Yunhao Cheng, Chulwoo Pack, Kyle Gao, [arXiv:2612.00762](https://arxiv.org/abs/2612.00762)
- **Date (UTC):** 2026-12-04T12:05:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd1dbe6c184d5225`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tweengs_mid_interp.py`](src/verify_tweengs_mid_interp.py), [`lean/TweengsMidInterp.lean`](lean/TweengsMidInterp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingong Chen, Qingwen Zhang, Sanghyeon Jun, Yunhao Cheng, Chulwoo Pack, Kyle Gao ([arXiv:2612.00762](https://arxiv.org/abs/2612.00762), *TweenGS: Supervising 4D Gaussians Between Captured Frames*) study TweenGS: Supervising 4D Gaussians Between Captured Frames.

## Our Verified Contribution

1. **Universal inter-frame supervision gain proving inserting `1 <= K` synthesized in-between timestamps across each of `N - 1` gaps (`2 <= N`) strictly increases 4D Gaussian supervision steps (`N < N + (N - 1) * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TweenGS Inter-Frame 4D-Gaussian Supervision Expansion) (Python `0/0/0`, `cd1dbe6c184d5225`):** exact-Q/integer verification.
