# 3D reconstruction and phenotyping of plants in field conditions using drone-based and 360-degree panoramic imaging: Constructive Lean 4 Universal geometric canopy-volume monotonicity proving larger plant height (`h1 <= h2`) and crown area (`a1 <= a2`) guarantee `>=` reconstructed canopy prism volume (`h1 * a1 <= h2 * a2`)

- **Original Paper:** Shambhavi Joshi, Ashlyn Rairdin, Elizabeth Tranel, Talukder Jubery, Soumik Sarkar, Asheesh K. Singh, [arXiv:2612.02831](https://arxiv.org/abs/2612.02831)
- **Date (UTC):** 2026-12-04T02:34:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c4a9ff82a1ba7b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_field_canopy_vol.py`](src/verify_field_canopy_vol.py), [`lean/FieldCanopyVol.lean`](lean/FieldCanopyVol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shambhavi Joshi, Ashlyn Rairdin, Elizabeth Tranel, Talukder Jubery, Soumik Sarkar, Asheesh K. Singh ([arXiv:2612.02831](https://arxiv.org/abs/2612.02831), *3D reconstruction and phenotyping of plants in field conditions using drone-based and 360-degree panoramic imaging*) study 3D reconstruction and phenotyping of plants in field conditions using drone-based and 360-degree panoramic imaging.

## Our Verified Contribution

1. **Universal geometric canopy-volume monotonicity proving larger plant height (`h1 <= h2`) and crown area (`a1 <= a2`) guarantee `>=` reconstructed canopy prism volume (`h1 * a1 <= h2 * a2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Field-Condition 3D Plant Phenotyping Canopy-Volume Monotonicity) (Python `0/0/0`, `c4a9ff82a1ba7b84`):** exact-Q/integer verification.
