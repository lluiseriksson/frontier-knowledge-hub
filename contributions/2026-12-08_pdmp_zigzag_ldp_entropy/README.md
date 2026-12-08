# Cycle #1990 — Empirical-Measure Large Deviations for PDMPs & Zig-Zag Symmetry (`arXiv:2612.11541`)

- **Paper:** Cinja Arndt, Pierre Nyquist, *On empirical-measure large deviations for piecewise deterministic Markov processes*, [`arXiv:2612.11541`](https://arxiv.org/abs/2612.11541) (`math.PR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pdmp_zigzag_ldp_entropy.py`](./verify_pdmp_zigzag_ldp_entropy.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/PdmpZigzagLdpEntropy.lean`](./lean/PdmpZigzagLdpEntropy.lean)

## Verified Core Results
1. **Poisson Relative Entropy & Donsker–Varadhan Rate Scaling (`eq:ell`, `eq:ell_Legendre`, `eq:D`):** Homogeneous scaling $\ell(a,b) = b\,\ell(a/b, 1)$, zero ground state $\ell(a,a)=0$, nonnegativity via rational Taylor/Padé bounds $\ell(a,b) \ge \frac{(a-b)^2}{2\max(a,b)} \ge 0$, and dual Legendre optimality at $c^* = \ln(a/b)$.
2. **Zig-Zag Finite-Rate Velocity Symmetry & Weak Continuity (`prop:ratezigzag_symmetry_diffable`, `eq:weakDerivative`):** Every empirical measure with $\mathcal{I}(\eta)<\infty$ satisfies velocity-margin balance $\eta^+ = \eta^-$ and Fokker–Planck switching divergence identity $\rho' = -(\phi^+ - \phi^-)\rho$.
