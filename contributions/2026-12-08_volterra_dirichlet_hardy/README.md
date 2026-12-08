# Sharp Coefficient Criteria for Volterra Operators on Hardy Spaces of Dirichlet Series (`arXiv:2612.11436`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Volterra operator feasibility weights $W_*(n)$, prime-sum Legendre concavity, and Cauchy–Dirichlet coefficient criteria on $\mathscr{H}^2$ (arXiv:2612.11436):

- Exact $\mathbb{Q}$ verification of strict concavity legendre transforms $2L - E_L - Q(u_R) + \alpha_L u_R \ge 0$, divisor weights $\sum_{k\mid N} (\log k)^2 / W_*(k) \lesssim (\log N)^2$, and $\mathscr{H}^2$ Dirichlet-series operator bounds.

## Files
- `verify_volterra_dirichlet_hardy.py` — pure-stdlib zero-float Dirichlet-series Volterra verifier.
- `lean/VolterraDirichletHardy.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
