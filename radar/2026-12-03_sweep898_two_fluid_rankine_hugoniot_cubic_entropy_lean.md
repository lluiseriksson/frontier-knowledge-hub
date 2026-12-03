# Sweep #898 — Stability of Measurable Equilibria for Compressible Two-Fluid Systems: Constructive Lean 4 Universal Burgers Cubic Entropy-Dissipation Law, Barotropic Relative-Entropy & Two-Fluid KE Split + Zero-Axiom [] Lax Kernel (`arXiv:2612.04248`)

- **Date (UTC):** 2026-12-03T11:43:36Z
- **Original author(s):** Alexis F. Vasseur, Ewelina Zatorska ([arXiv:2612.04248](https://arxiv.org/abs/2612.04248))
- **Contribution:** `contributions/2026-12-03_two-fluid-rankine-hugoniot-cubic-entropy-lean` (#868)
- **Verification:** Python `0/0/0` (`2cf0b49d3fa9da35`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Burgers Cubic Entropy Dissipation & Two-Fluid KE Split (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact relative-entropy shock stability.
  - **Rankine-Hugoniot Lax Family & Mixture KE Split Audit (`0/0/0`):** verifies `D_eta = -(u_L - u_R)^3 / 12 < 0` across all compressive shocks.
