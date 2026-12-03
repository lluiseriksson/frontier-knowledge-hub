# Sweep #944 — Uniqueness in Passive Imaging from Two-Surface Covariance Measurements: Constructive Lean 4 Universal Cross-Covariance PSD Form, Lagrange Coherence Bound |C(x,y)|^2 <= C(x,x)C(y,y) & Zero-Axiom [] Two-Surface Invertibility Kernel (`arXiv:2612.04202`)

- **Date (UTC):** 2026-12-03T11:43:41Z
- **Original author(s):** Bjoern Mueller, Thorsten Hohage ([arXiv:2612.04202](https://arxiv.org/abs/2612.04202))
- **Contribution:** `contributions/2026-12-03_passive-imaging-covariance-uniqueness-lean` (#914)
- **Verification:** Python `0/0/0` (`3ac743e0c47cf63f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Passive Covariance PSD & Lagrange Coherence Identity (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact positive-semidefiniteness and coherence bounds.
  - **Two-Surface Cross-Covariance Exact Source Inversion Audit (`0/0/0`):** verifies exact matrix recovery and `det C_11 = s_0 s_1 (det G_1)^2`.
