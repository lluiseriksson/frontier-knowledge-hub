# A regularized face-neighbor compact gas-kinetic scheme for three-dimensional compressible flows: Constructive Lean 4 Universal d-Dimensional Face-vs-Moore Stencil Strict Dominance (2*d + 1 < 3^d for all d >= 2)

- **Original Paper:** Yaqing Yang, Fengxiang Zhao, Xing Ji, Kun Xu, [arXiv:2612.02110](https://arxiv.org/abs/2612.02110)
- **Date (UTC):** 2026-12-03T17:03:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e454e26769527737`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_compact_gks_3d.py`](src/verify_compact_gks_3d.py), [`lean/CompactGks3d.lean`](lean/CompactGks3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaqing Yang, Fengxiang Zhao, Xing Ji, Kun Xu ([arXiv:2612.02110](https://arxiv.org/abs/2612.02110), *A regularized face-neighbor compact gas-kinetic scheme for three-dimensional compressible flows*) develop a regularized face-neighbor high-order compact gas-kinetic scheme for 3D compressible flows eliminating edge/corner halo stencils.

## Our Verified Contribution

1. **Universal d-Dimensional Face-vs-Moore Stencil Strict Dominance (2*d + 1 < 3^d for all d >= 2) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer 3D 7-vs-27 Stencil Reduction & Quadratic DOF Audit (Python `0/0/0`, `e454e26769527737`):** exact-Q/integer verification.
