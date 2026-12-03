# Bloch-Sphere Curvature of Quantum Evolutions: Constructive Lean 4 Denominator-Free Eq. (q13) Curvature Pythagoras & Constant-Hamiltonian Precession Laws

- **Original Paper:** Carlo Cafaro & James Schneeloch, [arXiv:2612.02104](https://arxiv.org/abs/2612.02104)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5364fc2fe104d6ea`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_bloch_sphere_curvature.py`](src/verify_bloch_sphere_curvature.py), [`lean/BlochSphereQuantumCurvature.lean`](lean/BlochSphereQuantumCurvature.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carlo Cafaro and James Schneeloch ([arXiv:2612.02104](https://arxiv.org/abs/2612.02104), *From the Geometric Formulation of the Schrödinger Equation to the Curvature of Quantum Evolutions*) decompose the Bloch-sphere acceleration into Darboux-frame components (`Eq. (q13)`: `a = v_dot T + v^2 (κ_g e_g + κ_n n)`) yielding `κ² = κ_g² + κ_n² = κ_g² + 1/R²`, and derive exact precession curvature laws for constant Hamiltonians.

## Our Verified Contribution

1. **Denominator-Free Bloch-Sphere Curvature Pythagoras (`||r||² ||v×a||² = (a·(r×v))² + ||v||⁶`) & Precession Laws (Lean 4):** Proves constructively over `Z^3` (`0 Classical.choice`, 3/3 theorems): (a) Lagrange identity + Darboux orthogonality `r·(r×v) = v·(r×v) = 0`; (b) the exact denominator-free `Eq. (q13)` curvature Pythagorean law `||r||² ||v×a||² = (a·(r×v))² + ||v||⁶` for ALL spherical states `r·v = 0, r·a = -||v||²`; and (c) exact constant-Hamiltonian precession (`v = ω×r, a = ω×v`): `r·v = v·a = 0`, `r·a = -||v||²`, and `||v×a||² = ||ω||² ||v||⁴`!
2. **260-Case Exact Rational Curvature & Precession Audit (Python `0/0/0`):** Verifies `180` general spherical `Eq. (q13)` (`κ² = κ_g² + 1` on unit Bloch sphere) states and `80` constant-Hamiltonian precession states in exact `Fraction`.
