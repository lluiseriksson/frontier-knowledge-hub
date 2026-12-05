# Bio-CSM: Constitutive-Set Mechanics for Anisotropic Hyperelastic Biological Soft Tissues: Constructive Lean 4 Universal Matrix-Fiber Strain-Energy Split proving positive isotropic matrix energy `1 <= wIso` plus anisotropic collagen-fiber energy `1 <= wFib` yields strictly larger total strain energy `wIso < wIso + wFib ∧ wFib < wIso + wFib` with exact fiber recovery `(wIso + wFib) - wIso = wFib`.

- **Original Paper:** Nasser Firouzi, Altaf Ahmad Lone, Timon Rabczuk, Xiaoying Zhuang, [arXiv:2612.06056](https://arxiv.org/abs/2612.06056)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e7780a5bbeca112`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_biocsm_soft_tis.py`](src/verify_biocsm_soft_tis.py), [`lean/BiocsmSoftTis.lean`](lean/BiocsmSoftTis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nasser Firouzi, Altaf Ahmad Lone, Timon Rabczuk, Xiaoying Zhuang ([arXiv:2612.06056](https://arxiv.org/abs/2612.06056), *Bio-CSM: Constitutive-Set Mechanics for Anisotropic Hyperelastic Biological Soft Tissues*) study Bio-CSM: Constitutive-Set Mechanics for Anisotropic Hyperelastic Biological Soft Tissues.

## Our Verified Contribution

1. **Universal Matrix-Fiber Strain-Energy Split proving positive isotropic matrix energy `1 <= wIso` plus anisotropic collagen-fiber energy `1 <= wFib` yields strictly larger total strain energy `wIso < wIso + wFib ∧ wFib < wIso + wFib` with exact fiber recovery `(wIso + wFib) - wIso = wFib`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bio-CSM Anisotropic Hyperelastic Strain-Energy Additive Decomposition) (Python `0/0/0`, `9e7780a5bbeca112`):** exact-Q/integer verification.
