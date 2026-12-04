# Sweep #5137 — SARe++: Appearance-Aware 3D Fragment Reassembly with Online Diffusion Reinforcement: Constructive Lean 4 Universal Fragment-Volume Conservation proving reassembling disjoint fragments `v1 + v2 + v3 = vTot` under rigid SE(3) transforms preserves total object volume regardless of assembly order `v3 + v1 + v2 = vTot ∧ v1 + v2 <= vTot` (`arXiv:2612.05199`)

- **Date (UTC):** 2026-12-04T19:00:32Z
- **Original author(s):** Hanze Jia, Chunshi Wang, Ziao Liu, Feiyuan Qu, Tan Tang, Dazhen Deng, Yawei Luo ([arXiv:2612.05199](https://arxiv.org/abs/2612.05199))
- **Contribution:** `contributions/2026-12-04_sarepp-3d-frag-lean` (#4991)
- **Verification:** Python `0/0/0` (`247d57ec960da592`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Fragment-Volume Conservation proving reassembling disjoint fragments `v1 + v2 + v3 = vTot` under rigid SE(3) transforms preserves total object volume regardless of assembly order `v3 + v1 + v2 = vTot ∧ v1 + v2 <= vTot` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SARe++ 3D Fragment-Reassembly Rigid-Body Volume Conservation) (`0/0/0`):** exact arithmetic audit (`247d57ec960da592`).
