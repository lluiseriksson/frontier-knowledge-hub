# Sweep #3980 — Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs: Constructive Lean 4 Universal speculative decoding speedup proving accepting `2 <= K` trajectory tokens per verification round over `1 <= M` rounds requires strictly fewer forward passes than step-by-step autoregressive decoding (`M < M * K`) (`arXiv:2612.01806`)

- **Date (UTC):** 2026-12-04T09:44:48Z
- **Original author(s):** Haibo Hu, Lianming Huang, Qiao Li, Chun Jason Xue ([arXiv:2612.01806](https://arxiv.org/abs/2612.01806))
- **Contribution:** `contributions/2026-12-04_trailblazer-spec-traj-lean` (#3880)
- **Verification:** Python `0/0/0` (`1273640dfd253388`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal speculative decoding speedup proving accepting `2 <= K` trajectory tokens per verification round over `1 <= M` rounds requires strictly fewer forward passes than step-by-step autoregressive decoding (`M < M * K`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Trailblazer Speculative Trajectory Decoding Step Dominance) (`0/0/0`):** exact arithmetic audit (`1273640dfd253388`).
