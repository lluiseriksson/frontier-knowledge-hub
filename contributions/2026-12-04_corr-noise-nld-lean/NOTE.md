# Uncovering nonlinear dynamics hidden by correlated noise: Constructive Lean 4 Universal Drift-Noise Variance Decomposition proving decomposing total observed variance `vTot = vDrift + vNoise` with colored-noise variance `1 <= vNoise` yields `vDrift < vTot` and exact noise remainder `vTot - vDrift = vNoise`.

- **Original Paper:** Cai Dieball, Leonardo Rydin Gorjão, Klaus Lehnertz et al., [arXiv:2611.41547](https://arxiv.org/abs/2611.41547)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`188cbed676b4c353`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_corr_noise_nld.py`](src/verify_corr_noise_nld.py), [`lean/CorrNoiseNld.lean`](lean/CorrNoiseNld.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cai Dieball, Leonardo Rydin Gorjão, Klaus Lehnertz et al. ([arXiv:2611.41547](https://arxiv.org/abs/2611.41547), *Uncovering nonlinear dynamics hidden by correlated noise*) study Uncovering nonlinear dynamics hidden by correlated noise.

## Our Verified Contribution

1. **Universal Drift-Noise Variance Decomposition proving decomposing total observed variance `vTot = vDrift + vNoise` with colored-noise variance `1 <= vNoise` yields `vDrift < vTot` and exact noise remainder `vTot - vDrift = vNoise`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Correlated-Noise Nonlinear-Dynamics Drift-Variance Partition) (Python `0/0/0`, `188cbed676b4c353`):** exact-Q/integer verification.
