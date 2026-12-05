# Reduced correlators and one-loop scattering in AdS: Constructive Lean 4 Universal AdS Loop Decomposition proving holographic reduced correlator amplitude `aTot` split into tree-level supergravity contact term `aTree` and finite one-loop unitarity term `1 <= aLoop` (`aTree + aLoop = aTot`) satisfies `aTree < aTot` and `aTot - aTree = aLoop`.

- **Original Paper:** Shai M. Chester, Rishi Mouland, Clément Virally, [arXiv:2611.37842](https://arxiv.org/abs/2611.37842)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7fef17e54191880`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ads_1l_redcorr.py`](src/verify_ads_1l_redcorr.py), [`lean/Ads1lRedcorr.lean`](lean/Ads1lRedcorr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shai M. Chester, Rishi Mouland, Clément Virally ([arXiv:2611.37842](https://arxiv.org/abs/2611.37842), *Reduced correlators and one-loop scattering in AdS*) study Reduced correlators and one-loop scattering in AdS.

## Our Verified Contribution

1. **Universal AdS Loop Decomposition proving holographic reduced correlator amplitude `aTot` split into tree-level supergravity contact term `aTree` and finite one-loop unitarity term `1 <= aLoop` (`aTree + aLoop = aTot`) satisfies `aTree < aTot` and `aTot - aTree = aLoop`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdS One-Loop Reduced-Correlator Tree-Plus-Loop Amplitude Partition) (Python `0/0/0`, `d7fef17e54191880`):** exact-Q/integer verification.
