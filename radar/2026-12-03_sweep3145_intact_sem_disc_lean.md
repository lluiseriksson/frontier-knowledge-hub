# Sweep #3145 — Harnessing Intact Semantic Representation for Discrete Visual Generation: Constructive Lean 4 Universal parallel-decoding speedup proving generating `B` images in `tp <= ta` parallel discrete-diffusion steps saves exact `B * (ta - tp)` sequential forward passes vs token-by-token AR decoding (`arXiv:2612.03282`)

- **Date (UTC):** 2026-12-04T04:51:10Z
- **Original author(s):** Yueming Pan, Xiaolong Sun, Tianci Bi, Yongjian Zhang, Jingwen Fu, Ruoyu Feng ([arXiv:2612.03282](https://arxiv.org/abs/2612.03282))
- **Contribution:** `contributions/2026-12-03_intact-sem-disc-lean` (#3054)
- **Verification:** Python `0/0/0` (`89feae53beda50eb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal parallel-decoding speedup proving generating `B` images in `tp <= ta` parallel discrete-diffusion steps saves exact `B * (ta - tp)` sequential forward passes vs token-by-token AR decoding (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Intact-Semantic Discrete Visual Diffusion Parallel-Sampling Step Savings) (`0/0/0`):** exact arithmetic audit (`89feae53beda50eb`).
