# Sweep #4775 — ShatterNet: Progress-Dependent Parameter Sharing for Multi-Agent Reinforcement Learning: Constructive Lean 4 Universal Partial-Sharing MARL Parameter Dominance proving sharing `pSh >= 1` trunk parameters across `nAg >= 2` agents with specialized heads `pSp` strictly beats independent networks (`pSh + nAg * pSp < nAg * (pSh + pSp)`) (`arXiv:2612.04531`)

- **Date (UTC):** 2026-12-04T18:58:28Z
- **Original author(s):** William Stone, Jayanth Mani, Leo Kozachkov ([arXiv:2612.04531](https://arxiv.org/abs/2612.04531))
- **Contribution:** `contributions/2026-12-04_shatternet-marl-lean` (#4629)
- **Verification:** Python `0/0/0` (`c573b8d240e7446e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Partial-Sharing MARL Parameter Dominance proving sharing `pSh >= 1` trunk parameters across `nAg >= 2` agents with specialized heads `pSp` strictly beats independent networks (`pSh + nAg * pSp < nAg * (pSh + pSp)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ShatterNet Progress-Dependent MARL Parameter-Sharing Savings Bound) (`0/0/0`):** exact arithmetic audit (`c573b8d240e7446e`).
