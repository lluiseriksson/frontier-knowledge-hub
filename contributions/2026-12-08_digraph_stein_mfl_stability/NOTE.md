# arXiv:2612.08490 — Mean-Field Limit and Long-Time Stability of Stochastic Digraph Stein Systems

- **arXiv:** `2612.08490`
- **Contribution ID:** `2026-12-08_digraph-stein-mfl-stability-08490`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only Lean 4.36.0 theorems covering:
1. Macroscopic relative-entropy decay criterion `thm:digraph_stability`: $\alpha = 2\lambda_{LSI}(\sigma^2/2 - \kappa \|K\|_\infty C_{\eta,2}) > 0 \iff \kappa \|K\|_\infty C_{\eta,2} < \sigma^2/2$, plus TVPinsker decay envelope.
2. Backward Kolmogorov $BL_V^*$ contractivity threshold $\lambda = \lambda_B - C_D C_B \kappa \|\eta\| M_* > 0$ (`thm:sec5-macro-contractivity`) and time-rescaling monotonicity $\tau = \sigma^2 t \implies \kappa_{\mathrm{eff}} = \kappa/\sigma^2$.
3. Digraph fiber operator $L^2(Q)$ bound $C_{\eta,2} \le C_A$ from uniform row-square condition $\frac{1}{N}\sum_{j=1}^N (A_{ij}^N)^2 \le C_A^2$ (`lem:eta-L2-operator`, `ass:basicgraph`).
4. Explicit weighted bounded Lipschitz $BL_V^*$ stability & practical chaos graph-modulus decomposition (`lem:sec5-drift-estimates`, `eq:graph-error-modulus`).
