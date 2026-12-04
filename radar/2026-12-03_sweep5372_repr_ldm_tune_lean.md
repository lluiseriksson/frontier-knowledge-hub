# Sweep #5372 — REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models: Constructive Lean 4 Universal Joint-Tuning Loss Contraction proving reducing denoising loss `lDiff' <= lDiff` and representation-reconstruction loss `lRec' <= lRec` under weight `lam` monotonically reduces joint objective `lDiff' + lam * lRec' <= lDiff + lam * lRec` (`arXiv:2612.05496`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Haowen Cui, Ge Wu, Shuo Chen, Jiajun Zhu, Chuanye Wang, Bo Dai, Xiang Li, Jun Li, Jian Yang ([arXiv:2612.05496](https://arxiv.org/abs/2612.05496))
- **Contribution:** `contributions/2026-12-04_repr-ldm-tune-lean` (#5208)
- **Verification:** Python `0/0/0` (`17d6fdd65d24b696`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Joint-Tuning Loss Contraction proving reducing denoising loss `lDiff' <= lDiff` and representation-reconstruction loss `lRec' <= lRec` under weight `lam` monotonically reduces joint objective `lDiff' + lam * lRec' <= lDiff + lam * lRec` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (REPR End-to-End Latent Diffusion Joint-Objective Contraction Bound) (`0/0/0`):** exact arithmetic audit (`17d6fdd65d24b696`).
