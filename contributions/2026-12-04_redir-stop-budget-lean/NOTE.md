# Learning to Redirect and Stop: Self-Teaching Control for Reasoning Models: Constructive Lean 4 Universal Early-Stop Reasoning Token Savings proving positive saved tokens `tSaved >= 1` under `tUsed + tSaved = tMax` enforces `tUsed < tMax`

- **Original Paper:** Ke Wang, Xiaoyi Wang, Linwei Hu, Freddy Lecue, [arXiv:2612.00480](https://arxiv.org/abs/2612.00480)
- **Date (UTC):** 2026-12-04T12:06:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5ce1b2dda728aa98`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_redir_stop_budget.py`](src/verify_redir_stop_budget.py), [`lean/RedirStopBudget.lean`](lean/RedirStopBudget.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ke Wang, Xiaoyi Wang, Linwei Hu, Freddy Lecue ([arXiv:2612.00480](https://arxiv.org/abs/2612.00480), *Learning to Redirect and Stop: Self-Teaching Control for Reasoning Models*) study Learning to Redirect and Stop: Self-Teaching Control for Reasoning Models.

## Our Verified Contribution

1. **Universal Early-Stop Reasoning Token Savings proving positive saved tokens `tSaved >= 1` under `tUsed + tSaved = tMax` enforces `tUsed < tMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Redirect-and-Stop Reasoning Token Savings Bound) (Python `0/0/0`, `5ce1b2dda728aa98`):** exact-Q/integer verification.
