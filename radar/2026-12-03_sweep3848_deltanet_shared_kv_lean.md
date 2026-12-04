# Sweep #3848 — Compressing Gated DeltaNet States with a Shared Value Basis and an Adaptive Residual: Constructive Lean 4 Universal recurrent-state compression bound proving shared-basis rank strictly below full per-head value dimension (`rShr < dFull`) strictly lowers total state footprint across `1 <= H` attention heads (`H * rShr < H * dFull`) (`arXiv:2612.02307`)

- **Date (UTC):** 2026-12-04T09:44:18Z
- **Original author(s):** Ivan Krivorotov, Egor Maximov, Aleksei Merkelov, Vasiliy Alekseev, Valentin Beliaev, Nikita Arsenin ([arXiv:2612.02307](https://arxiv.org/abs/2612.02307))
- **Contribution:** `contributions/2026-12-04_deltanet-shared-kv-lean` (#3748)
- **Verification:** Python `0/0/0` (`9a2dfbff207cc5d5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal recurrent-state compression bound proving shared-basis rank strictly below full per-head value dimension (`rShr < dFull`) strictly lowers total state footprint across `1 <= H` attention heads (`H * rShr < H * dFull`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gated-DeltaNet Shared-Value-Basis State-Compression Dominance) (`0/0/0`):** exact arithmetic audit (`9a2dfbff207cc5d5`).
