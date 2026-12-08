# Pathwise Non-Uniqueness for Stochastic Volterra Equations (`arXiv:2612.11270`)

- **Cycle:** `#1873` | **Contrib:** `#18384` | **Domain:** `math.PR` (Probability Theory & Stochastic Analysis)
- **Paper:** *When does pathwise uniqueness fail for stochastic Volterra equations? A kernel criterion and sharp H\"older exponents*, `arXiv:2612.11270`
- **Python Verifier:** [`verify_stochastic_volterra_nonuniqueness.py`](./verify_stochastic_volterra_nonuniqueness.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/StochasticVolterraNonuniqueness.lean`](./lean/StochasticVolterraNonuniqueness.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Singular Volterra Scaling Law (`Lem. scal`):** Under kernel $k(t) = t^{-\alpha}$ ($\alpha \in (0, 1/2)$) and diffusion $(x^+)^\xi$ ($\xi \in [1/2, \xi_*)$), rescaling $Y_t = c X_{\lambda t}$ with $B^\lambda_t = \lambda^{-1/2} B_{\lambda t}$ transforms data $(b, \nu)$ cleanly to
   $$(b', \nu') = \bigl(c\,\lambda^{1 - \alpha} b,\; c^{1 - \xi} \lambda^{1/2 - \alpha} \nu\bigr).$$
2. **Self-Similar Exponent Balance:** Matching drift vs noise rescaling fixes $c \lambda^{1-\alpha} = c^{1-\xi} \lambda^{1/2-\alpha} \iff c^\xi = \lambda^{-1/2}$, collapsing both $b$ and $\nu$ scale invariants simultaneously when $X$ solves non-Lipschitz Volterra SVE.
3. **Subcritical Kernel Exponent Regimes (`Thm. main`, `Cor. sharp`):** Exact rational checks of $\alpha \in (0, 1/2) \implies 1 - \alpha > 1/2 > 1/2 - \alpha > 0$, non-Lipschitz exponent range $\xi \in [1/2, 1)$, and $1 - \xi > 0$.
