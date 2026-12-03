# Algebraic Study of Dependency Equilibria: Constructive Lean 4 Universal Prisoner's Dilemma Spohn Algebraic Curve, Product-Nash det=0 & Zero-Axiom [] Payoff-9/5 Witness Kernel

- **Original Paper:** Angelo El Saliby, Moritz Jahn, Elke Neuhaus & Dominik Pultar, [arXiv:2612.04050](https://arxiv.org/abs/2612.04050)
- **Date (UTC):** 2026-12-03T09:22:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8aa88934bc6d85af`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_algebraic_dependency_equilibria.py`](src/verify_algebraic_dependency_equilibria.py), [`lean/AlgebraicDependencyEquilibria.lean`](lean/AlgebraicDependencyEquilibria.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Angelo El Saliby, Moritz Jahn, Elke Neuhaus, and Dominik Pultar ([arXiv:2612.04050](https://arxiv.org/abs/2612.04050), *Algebraic Study of Dependency Equilibria*) prove every Nash equilibrium is a Spohn dependency equilibrium and characterize boundary and interior dependency equilibria via algebraic ideals and Popper measures.

## Our Verified Contribution

1. **Universal Prisoner's Dilemma Spohn Equilibrium Algebraic Curve `2ad = 2ab + 5b^2 + bd`, Universal Product-Nash `det(p) = 0` & Zero-Axiom `[]` Interior `(3,2,2,8)/15` Witness Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves the exact iff algebraic curve characterization for symmetric PD dependency equilibria, proves product distributions have `det = 0`, and kernel-certifies the exact correlated interior Spohn equilibrium `(3,2,2,8)/15` yielding payoff `9/5 > 1` (strictly beating unique Nash `(D,D)`) with `det(p) = 4/45 != 0`!
2. **Matching-Pennies Nash Inclusion, PD Interior Spohn & Popper-Limit Cooperation-3 Curve Audit (Python `0/0/0`):** verifies exact rational conditional payoff equality and convergence along the Spohn curve to Pareto-optimal cooperation `(3,3)`.
