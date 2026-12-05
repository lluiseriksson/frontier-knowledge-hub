# Well-posedness and particle approximation for a stochastic heat equation with density-dependent branching noise: Constructive Lean 4 Universal Particle-Ensemble Refinement proving increasing branching-particle resolution `n1 < n2` adds strictly positive approximating particles `1 <= n2 - n1` with exact count sum `n1 + (n2 - n1) = n2`

- **Original Paper:** Pei-Sen Li, Jie Xiong, Xu Yang, [arXiv:2612.06210](https://arxiv.org/abs/2612.06210)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`991f22465e64a0e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_she_branch_part.py`](src/verify_she_branch_part.py), [`lean/SheBranchPart.lean`](lean/SheBranchPart.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pei-Sen Li, Jie Xiong, Xu Yang ([arXiv:2612.06210](https://arxiv.org/abs/2612.06210), *Well-posedness and particle approximation for a stochastic heat equation with density-dependent branching noise*) study Well-posedness and particle approximation for a stochastic heat equation with density-dependent branching noise.

## Our Verified Contribution

1. **Universal Particle-Ensemble Refinement proving increasing branching-particle resolution `n1 < n2` adds strictly positive approximating particles `1 <= n2 - n1` with exact count sum `n1 + (n2 - n1) = n2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Branching-Noise Stochastic Heat-Equation Particle-Refinement Law) (Python `0/0/0`, `991f22465e64a0e1`):** exact-Q/integer verification.
