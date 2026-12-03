# Sweep #868 — Critical Reynolds Number of Plane Poiseuille Flow: Constructive Lean 4 Universal Laminar Profile Symmetry/No-Slip/Positivity, Clamped Orr-Sommerfeld Mode Nonnegativity & Zero-Axiom [] Biharmonic Rayleigh 21/2 Kernel (`arXiv:2612.03003`)

- **Date (UTC):** 2026-12-03T10:29:44Z
- **Original author(s):** Stephen J. Walters, Andrew P. Bassom ([arXiv:2612.03003](https://arxiv.org/abs/2612.03003))
- **Contribution:** `contributions/2026-12-03_plane-poiseuille-reynolds-orr-sommerfeld-lean` (#838)
- **Verification:** Python `0/0/0` (`442f5044f8143f0e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Poiseuille Positivity/No-Slip & Zero-Axiom `[]` Biharmonic Rayleigh `21/2` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact laminar-flow & Orr-Sommerfeld dissipation algebra.
  - **Exact Polynomial Poiseuille Moments (`2/3, 8/15, 4/3`) & Clamped Biharmonic Audit (`0/0/0`):** verifies exact integration by parts `int (v'')^2 = int v D^4 v`.
