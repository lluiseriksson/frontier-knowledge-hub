# Sweep #676 — Recaman's Sequence at High Altitude: Zero-Axiom [] Lean 4 Kernel Evaluation a(0..20), Strict Game-Ratio Hierarchy 1/14 < 3/26 < 1/6 < 1/2 & All-Rational Monotonicity (`arXiv:2612.03291`)

- **Date (UTC):** 2026-12-03T05:43:56Z
- **Original author(s):** Clement Chardine ([arXiv:2612.03291](https://arxiv.org/abs/2612.03291))
- **Contribution:** `contributions/2026-12-03_recaman-high-altitude-zero-axiom-kernel-and-game-ratio-lean` (#658)
- **Verification:** Python `0/0/0` (`95cca72178d663dd`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Zero-Axiom `[]` Kernel Recaman `a(0..20)` & Strict Game-Ratio Monotonicity (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** certifies `a(0..20)` by pure kernel `rfl`, `1/14 < 3/26 < 1/6 < 1/2`, and strict monotonicity/ceiling `< 1/2` for all rational `1 <= c_1 < c_2`.
  - **1,001-Term Exact Recaman & Altitude-Game Audit (`0/0/0`):** audits `a(0..1000)` and exact `f(c) = (c-1)/(2c+2)` rational values.
