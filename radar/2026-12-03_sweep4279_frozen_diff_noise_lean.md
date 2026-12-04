# Sweep #4279 — Inference-time noise as a control axis for frozen diffusion models: Constructive Lean 4 Universal noise-search monotonicity proving selecting the best of two inference-time initial noise seeds never degrades single-seed quality (`s1 <= max s1 s2` and `s2 <= max s1 s2`) (`arXiv:2612.01015`)

- **Date (UTC):** 2026-12-04T12:05:24Z
- **Original author(s):** Hamidreza Behjoo, Yang Zhang ([arXiv:2612.01015](https://arxiv.org/abs/2612.01015))
- **Contribution:** `contributions/2026-12-04_frozen-diff-noise-lean` (#4176)
- **Verification:** Python `0/0/0` (`aa88f6cb159b862a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal noise-search monotonicity proving selecting the best of two inference-time initial noise seeds never degrades single-seed quality (`s1 <= max s1 s2` and `s2 <= max s1 s2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Frozen-Diffusion Inference-Time Noise Best-of-K Monotonicity) (`0/0/0`):** exact arithmetic audit (`aa88f6cb159b862a`).
