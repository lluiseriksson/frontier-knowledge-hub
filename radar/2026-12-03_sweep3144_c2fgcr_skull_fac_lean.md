# Sweep #3144 — C2F-GCR: A "Coarse-to-Fine" Two-Stage Generative Method for Craniofacial Reconstruction: Constructive Lean 4 Universal coarse-to-fine residual closure proving adding fine texture refinement `f_tgt - f_c` to coarse cranial mesh `f_c` recovers `f_tgt` identically, with refinement vanishing IFF coarse stage already matches target (`f_c = f_tgt`) (`arXiv:2612.03283`)

- **Date (UTC):** 2026-12-04T04:51:10Z
- **Original author(s):** Longqian Ma, Wei Hu, Wenfeng Zhang, Yi Zhang, Pan Zeng, Wen Yang ([arXiv:2612.03283](https://arxiv.org/abs/2612.03283))
- **Contribution:** `contributions/2026-12-03_c2fgcr-skull-fac-lean` (#3053)
- **Verification:** Python `0/0/0` (`f4387d9478fcb15f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal coarse-to-fine residual closure proving adding fine texture refinement `f_tgt - f_c` to coarse cranial mesh `f_c` recovers `f_tgt` identically, with refinement vanishing IFF coarse stage already matches target (`f_c = f_tgt`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (C2F-GCR Two-Stage Coarse-to-Fine Craniofacial Residual Closure Identity) (`0/0/0`):** exact arithmetic audit (`f4387d9478fcb15f`).
