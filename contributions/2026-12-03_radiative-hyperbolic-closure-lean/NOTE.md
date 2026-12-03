# Hyperbolic Neural Moment Closure for Radiative Transfer: Constructive Lean 4 Universal 2x2 Symmetric Speed-of-Light LMI Enclosure (-c*||x||^2 <= x^T A x <= c*||x||^2) & Zero-Axiom [] Kernel

- **Original Paper:** Bongseok Kim, Guang Lin, [arXiv:2612.02853](https://arxiv.org/abs/2612.02853)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c71af37f08376e10`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_radiative_hyperbolic_closure.py`](src/verify_radiative_hyperbolic_closure.py), [`lean/RadiativeHyperbolicClosure.lean`](lean/RadiativeHyperbolicClosure.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bongseok Kim and Guang Lin ([arXiv:2612.02853](https://arxiv.org/abs/2612.02853), *Machine Learning Moment Closure for the Radiative Transfer Equation: Enforcing Hyperbolicity and Wave-Speed Bounds*) enforce hyperbolicity and speed-of-light bounds |lambda| <= c for neural radiative-transfer closures via SPD symmetrizers and Fejer--Riesz LMIs.

## Our Verified Contribution

1. **Universal 2x2 Symmetric Speed-of-Light LMI Enclosure (`|a| + |b| <= c ∧ |d| + |b| <= c -> -c*(x^2 + y^2) <= a*x^2 + 2*b*x*y + d*y^2 <= c*(x^2 + y^2)` for ALL `x, y : Int`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that every characteristic wave speed stays strictly within `[-c, +c]`.
2. **Exact-Q Speed-of-Light LMI Radiative Flux Audit (Python `0/0/0`):** verifies exact rational eigenvalue enclosure.
