# Thrackle-based Optimization of Simplicial Refinement with the Reduced Coxeter-Freudenthal-Kuhn Decomposition: Constructive Lean 4 Universal 3D Tetrahedral CFK-Refinement Scaling proving refining `nTet >= 1` tetrahedra into 8 sub-tetrahedra each satisfies `nTet < 8 * nTet`

- **Original Paper:** John I. Parks, Raphaël Tinarrage, David M. Williams, [arXiv:2612.04742](https://arxiv.org/abs/2612.04742)
- **Date (UTC):** 2026-12-04T18:59:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c118d56a2e8c829`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_thrackle_cfk.py`](src/verify_thrackle_cfk.py), [`lean/ThrackleCfk.lean`](lean/ThrackleCfk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John I. Parks, Raphaël Tinarrage, David M. Williams ([arXiv:2612.04742](https://arxiv.org/abs/2612.04742), *Thrackle-based Optimization of Simplicial Refinement with the Reduced Coxeter-Freudenthal-Kuhn Decomposition*) study Thrackle-based Optimization of Simplicial Refinement with the Reduced Coxeter-Freudenthal-Kuhn Decomposition.

## Our Verified Contribution

1. **Universal 3D Tetrahedral CFK-Refinement Scaling proving refining `nTet >= 1` tetrahedra into 8 sub-tetrahedra each satisfies `nTet < 8 * nTet` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reduced Coxeter-Freudenthal-Kuhn Simplicial Refinement Multiplication Bound) (Python `0/0/0`, `8c118d56a2e8c829`):** exact-Q/integer verification.
