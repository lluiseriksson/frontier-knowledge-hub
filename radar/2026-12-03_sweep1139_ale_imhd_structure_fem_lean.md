# Sweep #1139 — Structure-Preserving ALE FEM for Two-Phase Inductionless MHD Flows: Constructive Lean 4 Universal Backward-Euler Unconditional Kinetic-Energy Dissipation, Two-Cell Divergence-Free Flux Cancellation & Zero-Axiom [] Kernel (`arXiv:2612.03292`)

- **Date (UTC):** 2026-12-03T14:18:26Z
- **Original author(s):** Shitian Dong, Haiyan Su, Zongze Yang, Quan Zhao ([arXiv:2612.03292](https://arxiv.org/abs/2612.03292))
- **Contribution:** `contributions/2026-12-03_ale-imhd-structure-fem-lean` (#1097)
- **Verification:** Python `0/0/0` (`9468b6761d5345fe`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Backward-Euler Unconditional Energy Decay & Div-Free Flux Cancellation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact ALE-IMHD stability.
  - **Exact-Q Energy Decay & Div-Free Audit (`0/0/0`):** confirms exact rational dissipation.
