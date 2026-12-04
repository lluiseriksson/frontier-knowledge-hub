# Sweep #2529 — Noise Disentanglement via Cross-Reconstruction for Noise-Robust Speaker Verification: Constructive Lean 4 Universal additive cross-reconstruction conservation (`(s1 + n2) + (s2 + n1) = (s1 + n1) + (s2 + n2)`) and exact noise-invariant speaker contrast `(s1 + n2) - (s2 + n2) = s1 - s2` (`arXiv:2612.01910`)

- **Date (UTC):** 2026-12-04T02:34:07Z
- **Original author(s):** Chong-Xin Gan, Youzhi Tu, Zhe Li, Zezhong Jin, Lishi Zuo, Man-Wai Mak ([arXiv:2612.01910](https://arxiv.org/abs/2612.01910))
- **Contribution:** `contributions/2026-12-03_speaker-noise-xrecon-lean` (#2454)
- **Verification:** Python `0/0/0` (`50abb10488921ed9`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal additive cross-reconstruction conservation (`(s1 + n2) + (s2 + n1) = (s1 + n1) + (s2 + n2)`) and exact noise-invariant speaker contrast `(s1 + n2) - (s2 + n2) = s1 - s2` (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Noise Disentanglement Cross-Reconstruction Conservation Laws) (`0/0/0`):** exact arithmetic audit (`50abb10488921ed9`).
