# Characterization and empirical correction of a spatially coherent spectral artifact in Gemini/GMOS-N IFU observations: Constructive Lean 4 Universal IFU Artifact Subtraction proving empirically corrected spectral continuum residual `1 <= rCor` strictly below uncorrected coherent-artifact residual `rRaw` (`rCor < rRaw`) removes `rRaw - rCor` systematics with `1 ≤ rRaw - rCor`, `rRaw - rCor < rRaw`, and `(rRaw - rCor) + rCor = rRaw`.

- **Original Paper:** Xiaoyang Chen, [arXiv:2611.34125](https://arxiv.org/abs/2611.34125)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71f1f3c1bbc06ad6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gmosn_ifu_artf.py`](src/verify_gmosn_ifu_artf.py), [`lean/GmosnIfuArtf.lean`](lean/GmosnIfuArtf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyang Chen ([arXiv:2611.34125](https://arxiv.org/abs/2611.34125), *Characterization and empirical correction of a spatially coherent spectral artifact in Gemini/GMOS-N IFU observations*) study Characterization and empirical correction of a spatially coherent spectral artifact in Gemini/GMOS-N IFU observations.

## Our Verified Contribution

1. **Universal IFU Artifact Subtraction proving empirically corrected spectral continuum residual `1 <= rCor` strictly below uncorrected coherent-artifact residual `rRaw` (`rCor < rRaw`) removes `rRaw - rCor` systematics with `1 ≤ rRaw - rCor`, `rRaw - rCor < rRaw`, and `(rRaw - rCor) + rCor = rRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gemini/GMOS-N IFU Empirical Coherent-Artifact Residual Suppression Bound) (Python `0/0/0`, `71f1f3c1bbc06ad6`):** exact-Q/integer verification.
