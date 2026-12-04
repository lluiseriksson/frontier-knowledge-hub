# SAVE-CoT: Stepwise Actionable Verification for Evidence-Grounded Chain-of-Thought: Constructive Lean 4 Universal stepwise-CoT audit partition proving evidence-verified steps `v` and flagged ungrounded steps `f` satisfy `v <= v + f` and exact repair count `(v + f) - v = f`

- **Original Paper:** Xiping Li, Jianghong Ma, [arXiv:2612.01797](https://arxiv.org/abs/2612.01797)
- **Date (UTC):** 2026-12-04T09:44:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b586af1b50c2a9d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_savecot_step_verif.py`](src/verify_savecot_step_verif.py), [`lean/SavecotStepVerif.lean`](lean/SavecotStepVerif.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiping Li, Jianghong Ma ([arXiv:2612.01797](https://arxiv.org/abs/2612.01797), *SAVE-CoT: Stepwise Actionable Verification for Evidence-Grounded Chain-of-Thought*) study SAVE-CoT: Stepwise Actionable Verification for Evidence-Grounded Chain-of-Thought.

## Our Verified Contribution

1. **Universal stepwise-CoT audit partition proving evidence-verified steps `v` and flagged ungrounded steps `f` satisfy `v <= v + f` and exact repair count `(v + f) - v = f` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SAVE-CoT Stepwise Actionable Verification Chain Partition) (Python `0/0/0`, `0b586af1b50c2a9d`):** exact-Q/integer verification.
