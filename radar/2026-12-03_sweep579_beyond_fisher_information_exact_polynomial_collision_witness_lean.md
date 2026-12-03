# Sweep #579 — Beyond Fisher Information: Constructive Lean 4 Exact Integer-Polynomial Experiment Pair with Identical Fisher Information I(t) = 4 + 36 t^4 Everywhere Yet Opposite Global Identifiability (`arXiv:2612.02099`)

- **Date (UTC):** 2026-12-03T02:44:33Z
- **Original author(s):** Mojtaba Soltanalian ([arXiv:2612.02099](https://arxiv.org/abs/2612.02099))
- **Contribution:** `contributions/2026-12-03_beyond-fisher-information-exact-polynomial-collision-witness-lean` (#563)
- **Verification:** Python `0/0/0` (`e90ab2bbaef9cc48`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Equal-Fisher / Opposite-Identifiability Polynomial Witness (Lean 4 `2/2`, `0 Classical.choice`):** proves `g_1(t) = (2t, 2t^3, 0, 0)` and `g_2(t) = (2(t-t^3), 2t^2, t^2, t^2)` share `I(t) = 4 + 36 t^4` for all `t`, while `g_1` is globally injective and `g_2(1) = g_2(-1)`.
  - **1,062-Check Polynomial Fisher-Geometry Audit (`0/0/0`):** verifies 101 Fisher equalities, 961 `g_1` separations, and the `g_2(±1)` collision.
