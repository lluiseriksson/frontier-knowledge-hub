# Sweep #1040 — Multifidelity Monte Carlo for Photon Radiotherapy Dose Functionals: Constructive Lean 4 Universal Control-Variate Variance Optimality, Universal Strict (1-rho^2) Reduction & Zero-Axiom [] rho=4/5 Kernel (`arXiv:2612.03922`)

- **Date (UTC):** 2026-12-03T12:59:59Z
- **Original author(s):** Catharine H. Clark, Dániel K. Hajnal, Mohammad Hussein, Ana Lourenço, Tristan Pryer ([arXiv:2612.03922](https://arxiv.org/abs/2612.03922))
- **Contribution:** `contributions/2026-12-03_mfmc-photon-dose-cv-lean` (#1005)
- **Verification:** Python `0/0/0` (`d0fa651de8dd732f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal MFMC Control-Variate Optimality & Strict Variance Reduction (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact `alpha* = cov/vL` optimality.
  - **`rho = 4/5` MFMC Variance Reduction Audit (`0/0/0`):** verifies exact `25 -> 9` (`9/25`) variance factor.
