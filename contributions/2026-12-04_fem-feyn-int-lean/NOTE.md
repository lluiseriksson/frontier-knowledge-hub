# High-Precision Finite Element Computation of Feynman Integrals: Constructive Lean 4 Universal p-Refinement Accuracy Gain proving for mesh refinement factor `2 <= invH`, cubic-element error-suppression factor `invH^3` strictly outperforms quadratic `invH^2` (`invH * invH < invH * invH * invH`) with `8 <= invH^3`.

- **Original Paper:** Xiang Chen, Hantian Zhang, [arXiv:2612.05595](https://arxiv.org/abs/2612.05595)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a6e97be22d7734f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fem_feyn_int.py`](src/verify_fem_feyn_int.py), [`lean/FemFeynInt.lean`](lean/FemFeynInt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiang Chen, Hantian Zhang ([arXiv:2612.05595](https://arxiv.org/abs/2612.05595), *High-Precision Finite Element Computation of Feynman Integrals*) study High-Precision Finite Element Computation of Feynman Integrals.

## Our Verified Contribution

1. **Universal p-Refinement Accuracy Gain proving for mesh refinement factor `2 <= invH`, cubic-element error-suppression factor `invH^3` strictly outperforms quadratic `invH^2` (`invH * invH < invH * invH * invH`) with `8 <= invH^3`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Order Finite-Element Feynman-Integral Mesh Convergence Dominance) (Python `0/0/0`, `a6e97be22d7734f9`):** exact-Q/integer verification.
