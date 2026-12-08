# Pesin's Entropy Formula for Non-Smooth Maps and Flows (`arXiv:2612.11268`)

- **Cycle:** `#1882` | **Contrib:** `#18393` | **Domain:** `math.AP` (Analysis of PDEs & Regular Lagrangian Flows)
- **Paper:** *Pesin's entropy formula for non-smooth maps and flows*, `arXiv:2612.11268`
- **Python Verifier:** [`verify_non_smooth_pesin_entropy_formula.py`](./verify_non_smooth_pesin_entropy_formula.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/NonSmoothPesinEntropyFormula.lean`](./lean/NonSmoothPesinEntropyFormula.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Non-Smooth Pesin Entropy Identity (`Thm. PesinRLF`, `Thm. PesinGeneral`):** For Regular Lagrangian flows $X_t$ of divergence-free $1$-periodic fields $b \in L^1_{\mathrm{loc}}(\mathbb{R}_+; W^{1+\theta,1}(\mathbb{T}^d))$ ($\theta \in (0,1)$) and $\mu$-preserving Lusin-Lipschitz maps $T$, metric entropy equals integrated positive Lyapunov exponents:
   $$h_{\mu}(T) = \int_{\mathbb{T}^d} \sum_{i=1}^{k(x)} \lambda_i^+(x)\, m_i(x)\, dx.$$
2. **Bounded-Density Invariant Measure Equivalence (`Lem. EquivMeasureSolution`):** Existence of pushforward invariant measure $(X_1)_\# \mu = \mu$ obeying bilateral Lebesgue comparison $0 < c\,\mathcal{L}^d \le \mu \le C\,\mathcal{L}^d$.
3. **Hyperbolic Arnold Cat & Volume-Preserving Lattice Checks:** Exact verification of divergence-free trace vanishing $\sum \lambda_i m_i = 0$ forcing $\sum \lambda_i^+ m_i = \sum \lambda_i^- m_i > 0$ on discrete symplectic/torus matrices.
