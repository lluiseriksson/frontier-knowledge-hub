# Sweep #5492 — SensiDiff: Distilling Structured Text Comparison into Encoder Models: Constructive Lean 4 Universal Structured-Diff Equivalence proving total edit count `ins + dels + subs = 0` holds if and only if insertions, deletions, and substitutions all vanish (`ins = 0 ∧ dels = 0 ∧ subs = 0`) (`arXiv:2612.05725`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jannis Vamvas, Michelle Wastl, Rico Sennrich ([arXiv:2612.05725](https://arxiv.org/abs/2612.05725))
- **Contribution:** `contributions/2026-12-04_sensidiff-enc-lean` (#5328)
- **Verification:** Python `0/0/0` (`cbc8560ae65cd85f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Structured-Diff Equivalence proving total edit count `ins + dels + subs = 0` holds if and only if insertions, deletions, and substitutions all vanish (`ins = 0 ∧ dels = 0 ∧ subs = 0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SensiDiff Structured Text-Comparison Edit-Distance Zero Characterization) (`0/0/0`):** exact arithmetic audit (`cbc8560ae65cd85f`).
