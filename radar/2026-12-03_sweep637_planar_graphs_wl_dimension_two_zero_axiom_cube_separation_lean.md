# Sweep #637 — Weisfeiler-Leman Dimension of Planar Graphs Is Two: Zero-Axiom [] Lean 4 1-WL Regular Blindness, Cube-vs-G8 2-WL Separation & Lagrange Gram PSD (`arXiv:2612.02788`)

- **Date (UTC):** 2026-12-03T04:38:57Z
- **Original author(s):** Alejandro Garcia, Pedro Montealegre, Martin Rios-Wilson & Jorge Valenzuela ([arXiv:2612.02788](https://arxiv.org/abs/2612.02788))
- **Contribution:** `contributions/2026-12-03_planar-graphs-wl-dimension-two-zero-axiom-cube-separation-lean` (#621)
- **Verification:** Python `0/0/0` (`d85d03f120e489ee`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Zero-Axiom `[]` 1-WL Regular Blindness & `Q_3`-vs-`G_8` 2-WL Separation (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves `dim_WL(Planar) >= 2` on explicit connected 3-regular planar graphs (`tr(A^3) = 0 != 12`) plus exact 3D Lagrange Gram PSD.
  - **Full 1-WL / 2-WL Refinement & 64-Pair Gram Audit (`0/0/0`):** confirms exact 1-WL indistinguishability and 2-WL separation on both planar pairs.
