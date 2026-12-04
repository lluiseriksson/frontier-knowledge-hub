# Sweep #4384 — Parity Replay: Recovering Unfiltered Rollouts from Filtered LLM Self-Training Logs: Constructive Lean 4 Universal XOR-parity recovery proving storing parity `xor a b` alongside retained rollout bit `a` exactly recovers filtered rollout bit `b` (`xor (xor a b) a = b`) (`arXiv:2612.00739`)

- **Date (UTC):** 2026-12-04T12:05:47Z
- **Original author(s):** Bo Li, Jiyu Wei, Zhanjie Zhang ([arXiv:2612.00739](https://arxiv.org/abs/2612.00739))
- **Contribution:** `contributions/2026-12-04_parity-replay-recov-lean` (#4281)
- **Verification:** Python `0/0/0` (`ff67fb2cd76083ec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal XOR-parity recovery proving storing parity `xor a b` alongside retained rollout bit `a` exactly recovers filtered rollout bit `b` (`xor (xor a b) a = b`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Parity-Replay Exact Self-Inverse Boolean-XOR Rollout Recovery) (`0/0/0`):** exact arithmetic audit (`ff67fb2cd76083ec`).
