# Revisiting Mechanical Hypotheses with Deformable RGB-D Maps: Constructive Lean 4 Universal Deformable-Map Partition Conservation proving scene surface elements `nTot` classified as rigid `nRig` vs mechanically deformable `nDef` (`nRig + nDef = nTot`) satisfy `nRig <= nTot ∧ nTot - nRig = nDef`

- **Original Paper:** Íñigo Cirauqui-Viloria (Universidad de Zaragoza), [arXiv:2612.05364](https://arxiv.org/abs/2612.05364)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c3d986c3246db3bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_deform_rgbd_mech.py`](src/verify_deform_rgbd_mech.py), [`lean/DeformRgbdMech.lean`](lean/DeformRgbdMech.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Íñigo Cirauqui-Viloria (Universidad de Zaragoza) ([arXiv:2612.05364](https://arxiv.org/abs/2612.05364), *Revisiting Mechanical Hypotheses with Deformable RGB-D Maps*) study Revisiting Mechanical Hypotheses with Deformable RGB-D Maps.

## Our Verified Contribution

1. **Universal Deformable-Map Partition Conservation proving scene surface elements `nTot` classified as rigid `nRig` vs mechanically deformable `nDef` (`nRig + nDef = nTot`) satisfy `nRig <= nTot ∧ nTot - nRig = nDef` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deformable RGB-D Mechanical Hypothesis Rigid-vs-Deformable Map Conservation) (Python `0/0/0`, `c3d986c3246db3bc`):** exact-Q/integer verification.
