# Positive Roots of Fewnomial Systems (`arXiv:2612.11382`)

Pure-stdlib exact rational/combinatorial verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of bivariate five-nomial sharpness $N_{\mathbb{Z}}(2,5)=N_{\mathbb{Q}}(2,5)=N_{\mathbb{R}}(2,5)=8$, binomial lower bounds $\binom{n+d}{n}$, and unified upper bounds $\frac{3}{2} 2^{\binom{d}{2}} n^d$ (arXiv:2612.11382):

- Exact verification over $\mathbb{Z}/\mathbb{Q}$ of the binomial lower bound $\binom{n+d}{n} \le \frac{3}{2} 2^{\binom{d}{2}} n^d$, exact attainment at $(n,d)=(2,1)$, and positive Gale circuit equations $B^\top \log L = 0$.

## Files
- `verify_positive_roots_fewnomial_systems.py` — pure-stdlib zero-float fewnomial bounds verifier.
- `lean/PositiveRootsFewnomialSystems.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
