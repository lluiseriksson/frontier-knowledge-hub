# Sweep #235 — Factorization of Stokes Matrices at a Third-Order Pole via Isomonodromy (`arXiv:2611.41194`)

- **Date (UTC):** 2026-12-02T05:49:39Z
- **Original author:** Xiaomeng Xu ([arXiv:2611.41194](https://arxiv.org/abs/2611.41194))
- **Contribution:** `contributions/2026-12-02_stokes-third-order-isomonodromy-3point-syzygy-all-n-frob-bound-and-casimir-invariance` (#214)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: af97c82d3cb4918c`; Lean 4.36.0 `9/9`, `0 Classical.choice`):**
  - Exact universal 3-point rational syzygy governing $d\Lambda_i/dt = 0$ (completing Lemma 2.1), certified alongside $3\times 3$ and $4\times 4$ skew-Hermitian $\mathbb{Q}[i]$ Lax verification.
  - Exact Frobenius-norm conservation $\frac{1}{2}\|N(t)\|_F^2 = \sum u_i(\mathrm{Im}(\Lambda_i) - \mathrm{Im}(B_{ii}))$ and all-$n$ list-inductive Cauchy–Schwarz global a-priori bound quantifying Lemma 2.1.
  - All-$n$ matrix trace cyclicity & Casimir conservation $d\mathrm{Tr}(B^k)/dt = 0$ ($k=1,2,3$), unconditional $2\times 2$ Stokes LU positivity $1+s_0 s_1 \ge 1 > 0$, and $n^2$ spectral-curve nodes.
