# SARe++: Appearance-Aware 3D Fragment Reassembly with Online Diffusion Reinforcement: Constructive Lean 4 Universal Fragment-Volume Conservation proving reassembling disjoint fragments `v1 + v2 + v3 = vTot` under rigid SE(3) transforms preserves total object volume regardless of assembly order `v3 + v1 + v2 = vTot ∧ v1 + v2 <= vTot`

- **Original Paper:** Hanze Jia, Chunshi Wang, Ziao Liu, Feiyuan Qu, Tan Tang, Dazhen Deng, Yawei Luo, [arXiv:2612.05199](https://arxiv.org/abs/2612.05199)
- **Date (UTC):** 2026-12-04T19:00:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`247d57ec960da592`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sarepp_3d_frag.py`](src/verify_sarepp_3d_frag.py), [`lean/Sarepp3dFrag.lean`](lean/Sarepp3dFrag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanze Jia, Chunshi Wang, Ziao Liu, Feiyuan Qu, Tan Tang, Dazhen Deng, Yawei Luo ([arXiv:2612.05199](https://arxiv.org/abs/2612.05199), *SARe++: Appearance-Aware 3D Fragment Reassembly with Online Diffusion Reinforcement*) study SARe++: Appearance-Aware 3D Fragment Reassembly with Online Diffusion Reinforcement.

## Our Verified Contribution

1. **Universal Fragment-Volume Conservation proving reassembling disjoint fragments `v1 + v2 + v3 = vTot` under rigid SE(3) transforms preserves total object volume regardless of assembly order `v3 + v1 + v2 = vTot ∧ v1 + v2 <= vTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SARe++ 3D Fragment-Reassembly Rigid-Body Volume Conservation) (Python `0/0/0`, `247d57ec960da592`):** exact-Q/integer verification.
