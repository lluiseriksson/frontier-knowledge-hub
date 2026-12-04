# SCULPT: Selective Class Unlearning with Layerwise Projection Transformations: Constructive Lean 4 Universal Orthogonal Projection Rank Conservation proving projecting out a non-trivial forget subspace (`1 <= rF <= d`) yields strictly lower retained subspace rank `d - rF < d` with exact direct-sum dimension conservation `(d - rF) + rF = d`

- **Original Paper:** Mahdieh Mirmahdi, Mahalakshmi Sabanayagam, Hemanth Saratchandran, Simon Lucey, [arXiv:2612.05678](https://arxiv.org/abs/2612.05678)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`887657c5894de25e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sculpt_unlearn.py`](src/verify_sculpt_unlearn.py), [`lean/SculptUnlearn.lean`](lean/SculptUnlearn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mahdieh Mirmahdi, Mahalakshmi Sabanayagam, Hemanth Saratchandran, Simon Lucey ([arXiv:2612.05678](https://arxiv.org/abs/2612.05678), *SCULPT: Selective Class Unlearning with Layerwise Projection Transformations*) study SCULPT: Selective Class Unlearning with Layerwise Projection Transformations.

## Our Verified Contribution

1. **Universal Orthogonal Projection Rank Conservation proving projecting out a non-trivial forget subspace (`1 <= rF <= d`) yields strictly lower retained subspace rank `d - rF < d` with exact direct-sum dimension conservation `(d - rF) + rF = d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SCULPT Layerwise Projection Unlearning Subspace-Dimension Partition) (Python `0/0/0`, `887657c5894de25e`):** exact-Q/integer verification.
