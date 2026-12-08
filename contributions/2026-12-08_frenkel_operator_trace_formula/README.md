# Cycle #2010 — Real-Variable Operator Trace & Frenkel Positive-Part Formula (`arXiv:2612.11682`)

- **Paper:** Filippo Girardi, *Frenkel's formula without complex analysis*, [`arXiv:2612.11682`](https://arxiv.org/abs/2612.11682) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational/spectral verifier: [`verify_frenkel_operator_trace_formula.py`](./verify_frenkel_operator_trace_formula.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/FrenkelOperatorTraceFormula.lean`](./lean/FrenkelOperatorTraceFormula.lean)

## Verified Core Results
1. **Spectral Positive-Part Integral Identity (`lem:2`, `eq:E_gamma`):** For finite-dimensional Hermitian matrices with rational eigenvalues $\lambda_1, \dots, \lambda_d$, integrating the positive-eigenvalue counting step function yields $\int_0^\infty n_+(X - s\mathbb{I})\,ds = \sum_i \max(0, \lambda_i) = \operatorname{Tr} X_+$, separating positive and negative spectral traces $\operatorname{Tr}(X) = \operatorname{Tr}(X_+) - \operatorname{Tr}(X_-)$.
2. **Real-Variable Frenkel Pencil Congruence (`eq:count`):** For $A \ge 0$ and $C > 0$, similarity rescaling $\lambda(C^{-1/2} A C^{-1/2}) = \lambda(A C^{-1})$ maps $n_+(A/t - C)$ over $t > 0$ into $\int_0^\infty n_+(C^{-1/2} A C^{-1/2} - t\mathbb{I})\,dt = \operatorname{Tr}(A C^{-1})$ without complex contour integration.
