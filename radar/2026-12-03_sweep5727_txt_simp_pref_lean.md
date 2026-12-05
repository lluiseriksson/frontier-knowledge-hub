# Sweep #5727 — Rethinking Text Simplification Evaluation as Preference Learning: Constructive Lean 4 Universal Bradley-Terry Preference Transitivity proving ordered simplification preference scores `sA < sB < sC` enforce strict transitivity `sA < sC` with exact margin composition `(sB - sA) + (sC - sB) = sC - sA` (`arXiv:2612.06254`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Michele Papucci, Felice Dell'Orletta, Giulia Venturi ([arXiv:2612.06254](https://arxiv.org/abs/2612.06254))
- **Contribution:** `contributions/2026-12-04_txt-simp-pref-lean` (#5551)
- **Verification:** Python `0/0/0` (`1de81c1c16ec1343`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bradley-Terry Preference Transitivity proving ordered simplification preference scores `sA < sB < sC` enforce strict transitivity `sA < sC` with exact margin composition `(sB - sA) + (sC - sB) = sC - sA` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Text-Simplification Preference-Learning Strict Transitivity & Margin Additivity) (`0/0/0`):** exact arithmetic audit (`1de81c1c16ec1343`).
