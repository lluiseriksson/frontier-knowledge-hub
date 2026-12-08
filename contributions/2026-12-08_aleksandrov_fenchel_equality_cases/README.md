# The Equality Cases of the Aleksandrov--Fenchel Inequality (`arXiv:2612.11359`)

- **Cycle:** `#1849` | **Contrib:** `#18360` | **Domain:** `math.MG` (Metric & Convex Geometry)
- **Paper:** *The equality cases of the Aleksandrov--Fenchel inequality*, `arXiv:2612.11359`
- **Python Verifier:** [`verify_aleksandrov_fenchel_equality_cases.py`](./verify_aleksandrov_fenchel_equality_cases.py) (`python -W error`, zero-float exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/AleksandrovFenchelEqualityCases.lean`](./lean/AleksandrovFenchelEqualityCases.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Aleksandrov--Fenchel Quadratic & Equality Scaling:** For convex bodies $K, L$ and $(n-2)$-tuple $\mathcal{C} = (C_1, \dots, C_{n-2})$ with $V_n(K,L,\mathcal{C}) > 0$ and scaling parameter $a = V_n(K,B,\mathcal{C})/V_n(L,B,\mathcal{C})$, exact homothety / support equivalence gives
   $$V_n(K, L, \mathcal{C})^2 = V_n(K, K, \mathcal{C})\, V_n(L, L, \mathcal{C}),$$
   verified over exact mixed-volume polynomials of axis-aligned boxes and convex polytopes.
2. **Quantitative Stability Constant Recursion (`Theorem s:stability`):** With $B \subseteq C_i \subseteq R B$, $M = R^n$, $K_0 = 4$, and $K_{j+1} = 68 R M^4 K_j + 23 M^3$, exact $L^2$-quotient stability satisfies $\min_{x \in \mathbb{R}^n} T_{\mathcal{F}}(f - \ell_x) \le K_{n-2} D_{\mathcal{F}}(f)$.
3. **Subspace Reduction Binomial Identity (`Pre:rank`):** When $C_1, \dots, C_d$ lie in a $d$-dimensional subspace $E$ ($1 \le d < n$), $\binom{n}{d} V_n(C_1, \dots, C_d, Q_1, \dots, Q_{n-d}) = V_E(C_1, \dots, C_d) V_{E^\perp}(\pi_{E^\perp} Q_1, \dots, \pi_{E^\perp} Q_{n-d})$.
