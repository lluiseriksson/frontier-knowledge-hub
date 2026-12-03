# A Priori tan Theta Theorem in Subspace Perturbation Theory: Constructive Lean 4 Universal 2x2 Davis-Kahan Riccati Identity, A Priori tan(theta) <= ||V||/delta Bound & Zero-Axiom [] Repulsion Kernel

- **Original Paper:** Artur V. Baranov, Alexander K. Motovilov, [arXiv:2612.03563](https://arxiv.org/abs/2612.03563)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4cbb3b3143ecdb9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_tan_theta_subspace_perturbation.py`](src/verify_tan_theta_subspace_perturbation.py), [`lean/TanThetaSubspacePerturbation.lean`](lean/TanThetaSubspacePerturbation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Artur V. Baranov and Alexander K. Motovilov ([arXiv:2612.03563](https://arxiv.org/abs/2612.03563), *The a priori tan Theta Theorem and other estimates in the subspace perturbation theory*) establish sharp a priori `tan Theta` subspace-perturbation bounds for self-adjoint operators.

## Our Verified Contribution

1. **Universal 2x2 Davis-Kahan/Motovilov Riccati Equation (`v*t^2 + delta*t - v = 0` from `gp^2 = delta^2 + 4v^2`), Universal A Priori `tan(theta) <= v/delta` Bound & Zero-Axiom `[]` Pythagorean Level-Repulsion Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that `t = 2v/(delta + gp)` solves the exact graph-subspace Riccati equation and satisfies `(2v)*delta <= v*(delta + gp)` for every repelled gap `gp >= delta`.
2. **4-Triple Pythagorean Riccati, Exact `sin(2*theta) = 2v/gp`, A Priori `tan(theta) < v/delta` & `sin(theta)` Audit (Python `0/0/0`):** verifies exact rational eigenvectors and perturbed trace/determinant invariants.
