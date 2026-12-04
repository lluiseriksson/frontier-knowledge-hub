# BiWAM: A Lightweight Bimanual World-Action Model with Causal Interaction Modeling: Constructive Lean 4 Universal bimanual action-space identity proving coupling two symmetric `D`-DoF arms across `H` planning steps yields exact bimanual trajectory dimension `H * (2 * D) = (2 * H) * D`

- **Original Paper:** Hongming Fu, Yuqi Yang, Zhimu Zhou, Junsen Zhang, Yixin Lin, Binhua Zuo, [arXiv:2612.01138](https://arxiv.org/abs/2612.01138)
- **Date (UTC):** 2026-12-04T09:45:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9dd638da7b6b6248`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_biwam_bimanual_act.py`](src/verify_biwam_bimanual_act.py), [`lean/BiwamBimanualAct.lean`](lean/BiwamBimanualAct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongming Fu, Yuqi Yang, Zhimu Zhou, Junsen Zhang, Yixin Lin, Binhua Zuo ([arXiv:2612.01138](https://arxiv.org/abs/2612.01138), *BiWAM: A Lightweight Bimanual World-Action Model with Causal Interaction Modeling*) study BiWAM: A Lightweight Bimanual World-Action Model with Causal Interaction Modeling.

## Our Verified Contribution

1. **Universal bimanual action-space identity proving coupling two symmetric `D`-DoF arms across `H` planning steps yields exact bimanual trajectory dimension `H * (2 * D) = (2 * H) * D` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BiWAM Bimanual World-Action Model Symmetric-Arm DoF Doubling) (Python `0/0/0`, `9dd638da7b6b6248`):** exact-Q/integer verification.
