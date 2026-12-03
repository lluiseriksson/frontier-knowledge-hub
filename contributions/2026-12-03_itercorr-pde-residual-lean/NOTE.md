# Iterative Physics-Informed Corrections (IterCorr) for PDE Solving: Constructive Lean 4 Universal K-Stage Linear-PDE Residual Telescoping Identity, Single-Stage Exact Annihilation & Zero-Axiom [] Kernel

- **Original Paper:** Jin Wu, Xinquan Huang, Paris Perdikaris, [arXiv:2612.03113](https://arxiv.org/abs/2612.03113)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03f788dcc903ebca`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_itercorr_pde_residual.py`](src/verify_itercorr_pde_residual.py), [`lean/ItercorrPdeResidual.lean`](lean/ItercorrPdeResidual.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jin Wu, Xinquan Huang, and Paris Perdikaris ([arXiv:2612.03113](https://arxiv.org/abs/2612.03113), *Iterative Physics-Informed Corrections for PDE Solving*) construct PDE solutions through sequential residual-driven additive corrector stages with annealed perturbations.

## Our Verified Contribution

1. **Universal `K`-Stage Additive Linear-PDE Residual Telescoping Identity (`f - L(u_K) = (f - L u_0) - sum_{k=0}^{K-1} L(c_k)`), Single-Stage Exact-Corrector Residual Annihilation & Zero-Axiom `[]` 4-Stage Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact multi-stage residual accounting.
2. **4-Stage Exact-Q Residual-Halving (`12 -> 3/4`) Audit (Python `0/0/0`):** certifies exact geometric residual decay.
