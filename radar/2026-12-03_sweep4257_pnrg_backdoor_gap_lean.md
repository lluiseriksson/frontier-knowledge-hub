# Sweep #4257 — PNRG: Black-Box Backdoor Detection for Text-to-Image Diffusion Models via Prompt-Null Reconstruction Gap: Constructive Lean 4 Universal backdoor-detection margin proving whenever benign reconstruction gap lies strictly below threshold `tau` and trojaned gap exceeds `tau` (`gCl < tau` and `tau < gTr`), detection margin splits additively (`gTr - gCl = (gTr - tau) + (tau - gCl)`) (`arXiv:2612.01062`)

- **Date (UTC):** 2026-12-04T12:05:19Z
- **Original author(s):** Zimo Yu, Bingzheng Wang, Xiaoyan Gu, Rong Yin, Yanwei Liu, Shan An ([arXiv:2612.01062](https://arxiv.org/abs/2612.01062))
- **Contribution:** `contributions/2026-12-04_pnrg-backdoor-gap-lean` (#4154)
- **Verification:** Python `0/0/0` (`80f86c5edfab6f87`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal backdoor-detection margin proving whenever benign reconstruction gap lies strictly below threshold `tau` and trojaned gap exceeds `tau` (`gCl < tau` and `tau < gTr`), detection margin splits additively (`gTr - gCl = (gTr - tau) + (tau - gCl)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PNRG Diffusion-Backdoor Prompt-Null Reconstruction-Gap Separation) (`0/0/0`):** exact arithmetic audit (`80f86c5edfab6f87`).
