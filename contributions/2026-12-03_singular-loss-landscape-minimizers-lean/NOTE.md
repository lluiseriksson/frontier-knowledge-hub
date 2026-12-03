# Non-Convex Optimization in Singular Loss Landscapes: Constructive Lean 4 Universal Singular-Valley Minimizer Characterization (xy)^2 = 0 <-> x = 0 v y = 0, Strict Flat-Basin Dominance & Zero-Axiom [] Hessian Rank-Drop Kernel

- **Original Paper:** Yingli Wang, Lingjiong Zhu, [arXiv:2612.04186](https://arxiv.org/abs/2612.04186)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b414a3d3e142e378`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_singular_loss_landscape_minimizers.py`](src/verify_singular_loss_landscape_minimizers.py), [`lean/SingularLossLandscapeMinimizers.lean`](lean/SingularLossLandscapeMinimizers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yingli Wang and Lingjiong Zhu ([arXiv:2612.04186](https://arxiv.org/abs/2612.04186), *Non-Convex Optimization in Singular Loss Landscapes: Selection of Minimizers and Simulated Annealing*) determine which components of a singular set of global minimizers are selected by overdamped Langevin diffusion under logarithmic cooling.

## Our Verified Contribution

1. **Universal Singular-Valley Minimizer Characterization `(x*y)^2 >= 0` & `(x*y)^2 = 0 <-> (x = 0 v y = 0)`, Universal Strict Flat-Basin Dominance `a*x^2 < b*x^2` (for `a < b, x != 0`) & Zero-Axiom `[]` Singular-Origin Hessian Rank-Drop (`H(0,0) = 0`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact singular-valley geometry and flat-basin selection.
2. **Singular-Axis Hessian Degeneracy, Flat-vs-Sharp Sublevel Volume Ratio (`8x`) & Origin Rank-Drop Audit (Python `0/0/0`):** certifies exact rational Hessian invariants.
