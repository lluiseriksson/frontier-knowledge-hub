# TextPredOpt: A Testbed for LLM Predict-then-Optimize with Textual Information: Constructive Lean 4 Universal Predict-then-Optimize Misalignment (SE(B)=2d^2 < 13d^2=SE(A) yet Reg(B)=d > 0) & Regret Nonnegativity

- **Original Paper:** Tinghan Ye, Pascal Van Hentenryck, [arXiv:2612.02419](https://arxiv.org/abs/2612.02419)
- **Date (UTC):** 2026-12-03T17:02:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21fe67c078fe766d`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_textpredopt_regret.py`](src/verify_textpredopt_regret.py), [`lean/TextpredoptRegret.lean`](lean/TextpredoptRegret.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tinghan Ye, Pascal Van Hentenryck ([arXiv:2612.02419](https://arxiv.org/abs/2612.02419), *TextPredOpt: A Testbed for LLM Predict-then-Optimize with Textual Information*) demonstrate across five text-aware decision tasks that lower prediction error does not imply lower decision regret (embeddings can raise regret by 22%-61%).

## Our Verified Contribution

1. **Universal Predict-then-Optimize Misalignment (SE(B)=2d^2 < 13d^2=SE(A) yet Reg(B)=d > 0) & Regret Nonnegativity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Counterexample MSE(B)<MSE(A) with Reg(B)>Reg(A) Audit (Python `0/0/0`, `21fe67c078fe766d`):** exact-Q/integer verification.
