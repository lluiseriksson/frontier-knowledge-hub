# Sweep #5275 — Text-Infused Attention and Foreground-Aware Modeling for Zero-Shot Temporal Action Detection: Constructive Lean 4 Universal Temporal-Action Frame Conservation proving untrimmed video frames `fTot` partitioned into foreground action segments `fFg` and background segments `fBg` (`fFg + fBg = fTot`) satisfy `fFg <= fTot ∧ fTot - fFg = fBg` (`arXiv:2612.05297`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yearang Lee, Ho-Joong Kim, Seong-Whan Lee ([arXiv:2612.05297](https://arxiv.org/abs/2612.05297))
- **Contribution:** `contributions/2026-12-04_fg-aware-zstad-lean` (#5111)
- **Verification:** Python `0/0/0` (`00b32ef9b2a074f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Temporal-Action Frame Conservation proving untrimmed video frames `fTot` partitioned into foreground action segments `fFg` and background segments `fBg` (`fFg + fBg = fTot`) satisfy `fFg <= fTot ∧ fTot - fFg = fBg` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Zero-Shot Temporal Action Detection Foreground-vs-Background Frame Conservation) (`0/0/0`):** exact arithmetic audit (`00b32ef9b2a074f2`).
