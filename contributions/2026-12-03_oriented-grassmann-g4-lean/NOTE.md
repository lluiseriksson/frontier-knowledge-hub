# Cup-length of oriented Grassmann manifolds G~_{n,4}: Constructive Lean 4 Universal Grassmannian Dimension Duality dim(n,k)=dim(n,n-k) & Inductive Cup-Length <= Dim Bound

- **Original Paper:** Antonije Subotic, [arXiv:2612.00495](https://arxiv.org/abs/2612.00495)
- **Date (UTC):** 2026-12-03T17:02:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80ea5a259769213e`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_oriented_grassmann_g4.py`](src/verify_oriented_grassmann_g4.py), [`lean/OrientedGrassmannG4.lean`](lean/OrientedGrassmannG4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antonije Subotic ([arXiv:2612.00495](https://arxiv.org/abs/2612.00495), *Cup-length of oriented Grassmann manifolds G~_{n,4}*) compute the exact Z_2-cup-length of the oriented 4-plane Grassmann manifold G~_{n,4} for all n >= 4.

## Our Verified Contribution

1. **Universal Grassmannian Dimension Duality dim(n,k)=dim(n,n-k) & Inductive Cup-Length <= Dim Bound (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Dimension & Duality Audit for n=4..15 (Python `0/0/0`, `80ea5a259769213e`):** exact-Q/integer verification.
