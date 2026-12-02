# Sweep #254 — 1D Fermion Ground-State & Finite-Temperature Free-Energy Convexity (`arXiv:2611.40980`)

- **Date (UTC):** 2026-12-02T07:12:24Z
- **Original author:** Thiago Carvalho Corso ([arXiv:2611.40980](https://arxiv.org/abs/2611.40980))
- **Contribution:** `contributions/2026-12-02_fermion-1d-ground-state-free-energy-convexity-nonconvex-sharpness-and-fem-one-third-floor` (#233)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: f8a2b5e0ecb93bb6`; Lean 4.36.0 `6/6`, `0 Classical.choice`, `1` axiom-free):**
  - Universal integer midpoint $\ell^1$-contraction $|b_+|+|b_-|\le |b|+|b'|$ and all-stride finite-temperature Helmholtz free-energy convexity $F_{n+k}(\beta)+F_{n-k}(\beta)\ge 2F_n(\beta)$ (directly verified on an exact rational 1D Coulomb lattice).
  - Axiom-free minimal 6-site non-convex step-potential counterexample to Lemma 2.2 (`W_avg = 4 > 3 = W_orig`).
  - Universal all-$M$ sharp $\frac{1}{3}$ P1 FEM mass-matrix spectral floor $\frac{1}{3}I \le I - \frac{\delta^2}{6}T_\delta \le I$ + gentle LaTeX audit.
