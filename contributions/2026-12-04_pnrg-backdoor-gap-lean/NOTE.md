# PNRG: Black-Box Backdoor Detection for Text-to-Image Diffusion Models via Prompt-Null Reconstruction Gap: Constructive Lean 4 Universal backdoor-detection margin proving whenever benign reconstruction gap lies strictly below threshold `tau` and trojaned gap exceeds `tau` (`gCl < tau` and `tau < gTr`), detection margin splits additively (`gTr - gCl = (gTr - tau) + (tau - gCl)`)

- **Original Paper:** Zimo Yu, Bingzheng Wang, Xiaoyan Gu, Rong Yin, Yanwei Liu, Shan An, [arXiv:2612.01062](https://arxiv.org/abs/2612.01062)
- **Date (UTC):** 2026-12-04T12:05:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80f86c5edfab6f87`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pnrg_backdoor_gap.py`](src/verify_pnrg_backdoor_gap.py), [`lean/PnrgBackdoorGap.lean`](lean/PnrgBackdoorGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zimo Yu, Bingzheng Wang, Xiaoyan Gu, Rong Yin, Yanwei Liu, Shan An ([arXiv:2612.01062](https://arxiv.org/abs/2612.01062), *PNRG: Black-Box Backdoor Detection for Text-to-Image Diffusion Models via Prompt-Null Reconstruction Gap*) study PNRG: Black-Box Backdoor Detection for Text-to-Image Diffusion Models via Prompt-Null Reconstruction Gap.

## Our Verified Contribution

1. **Universal backdoor-detection margin proving whenever benign reconstruction gap lies strictly below threshold `tau` and trojaned gap exceeds `tau` (`gCl < tau` and `tau < gTr`), detection margin splits additively (`gTr - gCl = (gTr - tau) + (tau - gCl)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PNRG Diffusion-Backdoor Prompt-Null Reconstruction-Gap Separation) (Python `0/0/0`, `80f86c5edfab6f87`):** exact-Q/integer verification.
