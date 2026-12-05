# Sweep #6824 — Low-regret Pathways for the Energy Transition under Uncertainty: Constructive Lean 4 Universal Minimax-Regret Cost Envelope proving adding bounded regret tolerance `1 <= reg` to nominal optimal transition cost `cOpt` strictly bounds worst-case cost `cOpt < cOpt + reg` with `(cOpt + reg) - cOpt = reg`. (`arXiv:2611.37609`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Gabriel Wiest, Evren Mert Turan, André Bardow et al. ([arXiv:2611.37609](https://arxiv.org/abs/2611.37609))
- **Contribution:** `contributions/2026-12-04_low-regret-et-lean` (#6563)
- **Verification:** Python `0/0/0` (`c43eda022295ba70`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Minimax-Regret Cost Envelope proving adding bounded regret tolerance `1 <= reg` to nominal optimal transition cost `cOpt` strictly bounds worst-case cost `cOpt < cOpt + reg` with `(cOpt + reg) - cOpt = reg`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Energy-Transition Low-Regret Pathway Worst-Case Cost-Envelope Bound) (`0/0/0`):** exact arithmetic audit (`c43eda022295ba70`).
