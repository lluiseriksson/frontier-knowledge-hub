# Sweep #4109 — Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression: Constructive Lean 4 Universal attention-mass conservation proving whenever anchor sink tokens absorb `mSink <= M` of total scaled attention weight `M`, residual spatial-content attention equals `M - mSink` with `mSink + (M - mSink) = M` (`arXiv:2612.01437`)

- **Date (UTC):** 2026-12-04T09:45:16Z
- **Original author(s):** Ziyang Wang, Chenxu Yao, Yu Tian, Qixi Lu, Lei Huang, Xinyi Zeng ([arXiv:2612.01437](https://arxiv.org/abs/2612.01437))
- **Contribution:** `contributions/2026-12-04_var-attn-sink-mass-lean` (#4009)
- **Verification:** Python `0/0/0` (`3f46e0eb80282fa5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal attention-mass conservation proving whenever anchor sink tokens absorb `mSink <= M` of total scaled attention weight `M`, residual spatial-content attention equals `M - mSink` with `mSink + (M - mSink) = M` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Next-Scale VAR Attention-Sink Probability-Mass Partition) (`0/0/0`):** exact arithmetic audit (`3f46e0eb80282fa5`).
