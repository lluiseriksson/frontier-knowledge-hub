# Sweep #5898 — Finite-Sample Valid and Asymptotically Efficient Simulation-Based Inference: Constructive Lean 4 Universal Finite-Sample Coverage Conservatism proving nominal, actual, and unit coverage levels `cNom <= cAct <= cMax` satisfy `cNom <= cMax` with exact overcoverage+miscoverage split `(cAct - cNom) + (cMax - cAct) = cMax - cNom` (`arXiv:2612.04938`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Behrooz Moosavi Ramezanzadeh, Jordan Awan ([arXiv:2612.04938](https://arxiv.org/abs/2612.04938))
- **Contribution:** `contributions/2026-12-04_fin-samp-sbi-eff-lean` (#5722)
- **Verification:** Python `0/0/0` (`2114a770e12f5eac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Finite-Sample Coverage Conservatism proving nominal, actual, and unit coverage levels `cNom <= cAct <= cMax` satisfy `cNom <= cMax` with exact overcoverage+miscoverage split `(cAct - cNom) + (cMax - cAct) = cMax - cNom` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Finite-Sample Valid Simulation-Based Inference Coverage Sandwich) (`0/0/0`):** exact arithmetic audit (`2114a770e12f5eac`).
