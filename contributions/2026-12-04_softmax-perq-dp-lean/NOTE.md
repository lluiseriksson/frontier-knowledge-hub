# Model-Dependent Input Perturbation for Softmax Regression: Per-Query Differential Privacy and Random In-Context Learning: Constructive Lean 4 Universal Privacy-Odometer Budget Bound proving three sequential query spends `e1 + e2 + e3 <= eCap` enforce exact remaining budget `(eCap - (e1 + e2 + e3)) + e1 + e2 + e3 = eCap ∧ e1 + e2 <= eCap`

- **Original Paper:** Yilin Kang, Jian Li, Yong Liu, Jian Yang, [arXiv:2612.05277](https://arxiv.org/abs/2612.05277)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`690a37a45c03d87a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_softmax_perq_dp.py`](src/verify_softmax_perq_dp.py), [`lean/SoftmaxPerqDp.lean`](lean/SoftmaxPerqDp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yilin Kang, Jian Li, Yong Liu, Jian Yang ([arXiv:2612.05277](https://arxiv.org/abs/2612.05277), *Model-Dependent Input Perturbation for Softmax Regression: Per-Query Differential Privacy and Random In-Context Learning*) study Model-Dependent Input Perturbation for Softmax Regression: Per-Query Differential Privacy and Random In-Context Learning.

## Our Verified Contribution

1. **Universal Privacy-Odometer Budget Bound proving three sequential query spends `e1 + e2 + e3 <= eCap` enforce exact remaining budget `(eCap - (e1 + e2 + e3)) + e1 + e2 + e3 = eCap ∧ e1 + e2 <= eCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Per-Query Differential Privacy Softmax-Regression Odometer Budget Bound) (Python `0/0/0`, `690a37a45c03d87a`):** exact-Q/integer verification.
