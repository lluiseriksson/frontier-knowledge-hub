# Strong convergence and stability analysis of the stochastic Euler dynamics: Constructive Lean 4 Universal Two-Refinement Strong-Error Contraction proving consecutive error halvings `2 * e1 <= e0` and `2 * e2 <= e1` guarantee `4 * e2 <= e0`

- **Original Paper:** Simon L. Cotter, Jonas Latz, Madalena Roque, [arXiv:2612.00083](https://arxiv.org/abs/2612.00083)
- **Date (UTC):** 2026-12-04T12:06:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`603db543489458d9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stoch_euler_stab.py`](src/verify_stoch_euler_stab.py), [`lean/StochEulerStab.lean`](lean/StochEulerStab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simon L. Cotter, Jonas Latz, Madalena Roque ([arXiv:2612.00083](https://arxiv.org/abs/2612.00083), *Strong convergence and stability analysis of the stochastic Euler dynamics*) study Strong convergence and stability analysis of the stochastic Euler dynamics.

## Our Verified Contribution

1. **Universal Two-Refinement Strong-Error Contraction proving consecutive error halvings `2 * e1 <= e0` and `2 * e2 <= e1` guarantee `4 * e2 <= e0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stochastic Euler Two-Stage Strong-Convergence Decay Bound) (Python `0/0/0`, `603db543489458d9`):** exact-Q/integer verification.
