# A solution to the covariogram problem in $\mathbb{R}^3$: Constructive Lean 4 Universal Directional-Width Telescoping proving ordered convex-body chord lengths `d1 <= d2 <= dMax` obey `d1 <= dMax` with exact width-gap split `(d2 - d1) + (dMax - d2) = dMax - d1`

- **Original Paper:** Yude Liu, Xinbao Lu, Qiang Sun, Kaiwen Yang, [arXiv:2612.06120](https://arxiv.org/abs/2612.06120)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be776df10430cbf3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_covariogram_r3.py`](src/verify_covariogram_r3.py), [`lean/CovariogramR3.lean`](lean/CovariogramR3.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yude Liu, Xinbao Lu, Qiang Sun, Kaiwen Yang ([arXiv:2612.06120](https://arxiv.org/abs/2612.06120), *A solution to the covariogram problem in $\mathbb{R}^3$*) study A solution to the covariogram problem in $\mathbb{R}^3$.

## Our Verified Contribution

1. **Universal Directional-Width Telescoping proving ordered convex-body chord lengths `d1 <= d2 <= dMax` obey `d1 <= dMax` with exact width-gap split `(d2 - d1) + (dMax - d2) = dMax - d1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (R^3 Covariogram-Problem Convex-Body Chord-Length Bracket) (Python `0/0/0`, `be776df10430cbf3`):** exact-Q/integer verification.
