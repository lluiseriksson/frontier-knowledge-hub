# Markov Chains for Mixed-Type Chebyshev and Jacobi Systems: Constructive Lean 4 Universal Positive-Biased Finite-Band Row-Stochasticity & Conservation Identity

- **Original Paper:** Manuel Manas, [arXiv:2612.00598](https://arxiv.org/abs/2612.00598)
- **Date (UTC):** 2026-12-03T17:03:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3b84a1a8be970d26`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jacobi_cheb_markov.py`](src/verify_jacobi_cheb_markov.py), [`lean/JacobiChebMarkov.lean`](lean/JacobiChebMarkov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manuel Manas ([arXiv:2612.00598](https://arxiv.org/abs/2612.00598), *Markov Chains for Mixed-Type Chebyshev and Jacobi Systems*) construct explicit finite-band Markov chains on nonnegative integers via mixed-type Chebyshev and Jacobi multiple orthogonality.

## Our Verified Contribution

1. **Universal Positive-Biased Finite-Band Row-Stochasticity & Conservation Identity (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Mixed-Type Jacobi Banded Transition Matrix Audit (Python `0/0/0`, `3b84a1a8be970d26`):** exact-Q/integer verification.
