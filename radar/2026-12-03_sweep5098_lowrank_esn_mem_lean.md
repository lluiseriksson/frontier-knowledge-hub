# Sweep #5098 — Rank as a memory dial: structure and limits of low-rank echo state networks: Constructive Lean 4 Universal Low-Rank Reservoir Compression Bound proving that for an `N`-unit reservoir factored at rank `r` with `2 * r <= N`, factored parameter count `2 * r * N` is strictly bounded by dense reservoir weights `N * N`, and tightening rank `r' <= r` monotonically reduces `2 * r' * N <= 2 * r * N` (`arXiv:2612.05144`)

- **Date (UTC):** 2026-12-04T19:00:21Z
- **Original author(s):** Jongha Jeon, Jinhyung Kim ([arXiv:2612.05144](https://arxiv.org/abs/2612.05144))
- **Contribution:** `contributions/2026-12-04_lowrank-esn-mem-lean` (#4952)
- **Verification:** Python `0/0/0` (`6c2bceef3c30d9d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Low-Rank Reservoir Compression Bound proving that for an `N`-unit reservoir factored at rank `r` with `2 * r <= N`, factored parameter count `2 * r * N` is strictly bounded by dense reservoir weights `N * N`, and tightening rank `r' <= r` monotonically reduces `2 * r' * N <= 2 * r * N` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Low-Rank Echo State Network Rank-Bounded Memory-Capacity & Parameter Savings) (`0/0/0`):** exact arithmetic audit (`6c2bceef3c30d9d0`).
