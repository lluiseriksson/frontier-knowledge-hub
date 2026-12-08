# Cycle #2165 — Cavity QED Dicke Lindbladian & Superradiant Trace Conservation (`arXiv:2612.11362`)

- **Paper:** Maksym Prodius, Tanoy Kanti Konar, Jakub Zakrzewski, *Mpemba-like acceleration of superradiant relaxation in cavity QED*, [`arXiv:2612.11362`](https://arxiv.org/abs/2612.11362) (`cond-mat.quant-gas`, `quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_mpemba_superradiant_lindblad_decay.py`](./verify_mpemba_superradiant_lindblad_decay.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MpembaSuperradiantLindbladDecay.lean`](./lean/MpembaSuperradiantLindbladDecay.lean)

## Verified Core Results
1. **Dicke Cavity Lindbladian (`eq:hamiltonian`, `D[a] rho`):** Exact matrix verification on finite Fock truncation checking Hermiticity of $H$, exact tracelessness $\operatorname{Tr}(\mathcal{D}[a]\rho) = 0$ and $\operatorname{Tr}(-i[H,\rho]) = 0$, guaranteeing $\frac{d}{dt}\operatorname{Tr}(\rho) = 0$.
2. **Eigenmode Mpemba Gap Acceleration (`eq:gen_sol`):** Exact rational checks on vanishing zero-mode overlaps $c_1(0) = 0$ yielding strictly faster asymptotic relaxation controlled by $|\operatorname{Re} \lambda_2| > |\operatorname{Re} \lambda_1|$.
