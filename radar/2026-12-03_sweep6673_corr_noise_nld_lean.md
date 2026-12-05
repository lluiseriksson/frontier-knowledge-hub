# Sweep #6673 — Uncovering nonlinear dynamics hidden by correlated noise: Constructive Lean 4 Universal Drift-Noise Variance Decomposition proving decomposing total observed variance `vTot = vDrift + vNoise` with colored-noise variance `1 <= vNoise` yields `vDrift < vTot` and exact noise remainder `vTot - vDrift = vNoise`. (`arXiv:2611.41547`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Cai Dieball, Leonardo Rydin Gorjão, Klaus Lehnertz et al. ([arXiv:2611.41547](https://arxiv.org/abs/2611.41547))
- **Contribution:** `contributions/2026-12-04_corr-noise-nld-lean` (#6412)
- **Verification:** Python `0/0/0` (`188cbed676b4c353`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Drift-Noise Variance Decomposition proving decomposing total observed variance `vTot = vDrift + vNoise` with colored-noise variance `1 <= vNoise` yields `vDrift < vTot` and exact noise remainder `vTot - vDrift = vNoise`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Correlated-Noise Nonlinear-Dynamics Drift-Variance Partition) (`0/0/0`):** exact arithmetic audit (`188cbed676b4c353`).
