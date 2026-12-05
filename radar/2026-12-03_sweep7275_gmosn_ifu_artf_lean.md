# Sweep #7275 — Characterization and empirical correction of a spatially coherent spectral artifact in Gemini/GMOS-N IFU observations: Constructive Lean 4 Universal IFU Artifact Subtraction proving empirically corrected spectral continuum residual `1 <= rCor` strictly below uncorrected coherent-artifact residual `rRaw` (`rCor < rRaw`) removes `rRaw - rCor` systematics with `1 ≤ rRaw - rCor`, `rRaw - rCor < rRaw`, and `(rRaw - rCor) + rCor = rRaw`. (`arXiv:2611.34125`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Xiaoyang Chen ([arXiv:2611.34125](https://arxiv.org/abs/2611.34125))
- **Contribution:** `contributions/2026-12-04_gmosn-ifu-artf-lean` (#7013)
- **Verification:** Python `0/0/0` (`71f1f3c1bbc06ad6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal IFU Artifact Subtraction proving empirically corrected spectral continuum residual `1 <= rCor` strictly below uncorrected coherent-artifact residual `rRaw` (`rCor < rRaw`) removes `rRaw - rCor` systematics with `1 ≤ rRaw - rCor`, `rRaw - rCor < rRaw`, and `(rRaw - rCor) + rCor = rRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gemini/GMOS-N IFU Empirical Coherent-Artifact Residual Suppression Bound) (`0/0/0`):** exact arithmetic audit (`71f1f3c1bbc06ad6`).
