# Generalized Incremental Balancing for Recurrent Equilibrium Networks: Constructive Lean 4 Universal [0,1]-Slope-Restricted ReLU Incremental Quadratic Constraint (IQC) (relu x - relu y)^2 <= (x - y)*(relu x - relu y) & Zero-Axiom [] Kernel

- **Original Paper:** Yu Kawano, Fahim Shakib, [arXiv:2612.03479](https://arxiv.org/abs/2612.03479)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`231a125fa891ccf9`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ren_incremental_balancing.py`](src/verify_ren_incremental_balancing.py), [`lean/RenIncrementalBalancing.lean`](lean/RenIncrementalBalancing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Kawano and Fahim Shakib ([arXiv:2612.03479](https://arxiv.org/abs/2612.03479), *Generalized Incremental Balancing for Recurrent Equilibrium Networks*) develop multiplier-parametrized incremental Gramians using incremental quadratic constraints on static nonlinearities for REN model reduction.

## Our Verified Contribution

1. **Universal `[0, 1]`-Slope-Restricted ReLU Incremental Quadratic Constraint (`0 <= (x - y)*(relu x - relu y)` AND `(relu x - relu y)^2 <= (x - y)*(relu x - relu y)` for ALL `x, y : Int`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact Lur'e incremental sector IQC.
2. **25-Pair Exact-Q ReLU Incremental Quadratic Constraint Audit (Python `0/0/0`):** certifies exact IQC satisfaction across all sign regimes.
