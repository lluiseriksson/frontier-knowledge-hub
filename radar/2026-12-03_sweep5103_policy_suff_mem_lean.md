# Sweep #5103 — What Should an Embodied Policy Model Remember? Learning Policy-Sufficient Memory for Non-Markovian Robotic Control: Constructive Lean 4 Universal Policy-Sufficient Compression Bound proving discarding `kRed >= 1` policy-irrelevant history tokens (`kSuff + kRed = hFull`) strictly lowers control-loop memory `kSuff < hFull ∧ hFull - kSuff = kRed` (`arXiv:2612.05151`)

- **Date (UTC):** 2026-12-04T19:00:22Z
- **Original author(s):** Junyang Shu, Yongtao Wang ([arXiv:2612.05151](https://arxiv.org/abs/2612.05151))
- **Contribution:** `contributions/2026-12-04_policy-suff-mem-lean` (#4957)
- **Verification:** Python `0/0/0` (`542a2d2c9278ff88`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Policy-Sufficient Compression Bound proving discarding `kRed >= 1` policy-irrelevant history tokens (`kSuff + kRed = hFull`) strictly lowers control-loop memory `kSuff < hFull ∧ hFull - kSuff = kRed` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Policy-Sufficient Memory History-Compression Bound for Non-Markovian Robotics) (`0/0/0`):** exact arithmetic audit (`542a2d2c9278ff88`).
