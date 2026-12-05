# Sweep #6198 — Bio-CSM: Constitutive-Set Mechanics for Anisotropic Hyperelastic Biological Soft Tissues: Constructive Lean 4 Universal Matrix-Fiber Strain-Energy Split proving positive isotropic matrix energy `1 <= wIso` plus anisotropic collagen-fiber energy `1 <= wFib` yields strictly larger total strain energy `wIso < wIso + wFib ∧ wFib < wIso + wFib` with exact fiber recovery `(wIso + wFib) - wIso = wFib`. (`arXiv:2612.06056`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Nasser Firouzi, Altaf Ahmad Lone, Timon Rabczuk, Xiaoying Zhuang ([arXiv:2612.06056](https://arxiv.org/abs/2612.06056))
- **Contribution:** `contributions/2026-12-04_biocsm-soft-tis-lean` (#5985)
- **Verification:** Python `0/0/0` (`9e7780a5bbeca112`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Matrix-Fiber Strain-Energy Split proving positive isotropic matrix energy `1 <= wIso` plus anisotropic collagen-fiber energy `1 <= wFib` yields strictly larger total strain energy `wIso < wIso + wFib ∧ wFib < wIso + wFib` with exact fiber recovery `(wIso + wFib) - wIso = wFib`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Bio-CSM Anisotropic Hyperelastic Strain-Energy Additive Decomposition) (`0/0/0`):** exact arithmetic audit (`9e7780a5bbeca112`).
