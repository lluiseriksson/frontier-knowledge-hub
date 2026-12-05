# Structural Regularisation for Second-Order Function-on-Function Regression: Constructive Lean 4 Universal Second-Order Interaction Expansion proving augmenting `1 <= dLin` linear functional basis terms with `1 <= dQuad` quadratic interaction terms strictly expands model basis `dLin < dLin + dQuad ∧ dQuad < dLin + dQuad` with exact recovery `(dLin + dQuad) - dLin = dQuad`.

- **Original Paper:** Zhong Jing Yap, Dharini Pathmanathan, Sophie Dabo-Niang, Han Lin Shang, [arXiv:2612.05033](https://arxiv.org/abs/2612.05033)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df1296ef6e13f11c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fof_2nd_reg.py`](src/verify_fof_2nd_reg.py), [`lean/Fof2ndReg.lean`](lean/Fof2ndReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhong Jing Yap, Dharini Pathmanathan, Sophie Dabo-Niang, Han Lin Shang ([arXiv:2612.05033](https://arxiv.org/abs/2612.05033), *Structural Regularisation for Second-Order Function-on-Function Regression*) study Structural Regularisation for Second-Order Function-on-Function Regression.

## Our Verified Contribution

1. **Universal Second-Order Interaction Expansion proving augmenting `1 <= dLin` linear functional basis terms with `1 <= dQuad` quadratic interaction terms strictly expands model basis `dLin < dLin + dQuad ∧ dQuad < dLin + dQuad` with exact recovery `(dLin + dQuad) - dLin = dQuad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Second-Order Function-on-Function Linear-Plus-Quadratic Basis Count) (Python `0/0/0`, `df1296ef6e13f11c`):** exact-Q/integer verification.
