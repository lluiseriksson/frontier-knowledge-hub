# Count-Model Validation and Vector NSI Inference with Public CONUS+ Reactor Spectra: Constructive Lean 4 Universal Reactor-On Event Partition proving total germanium-detector counts `tot = sig + bkg` combining CEνNS signal `sig` and reactor-off background `1 <= bkg` satisfy `sig < tot` and `tot - sig = bkg`.

- **Original Paper:** Ch. M. Benavides, C. S. Muñoz-López, B. C. Canas et al., [arXiv:2611.38127](https://arxiv.org/abs/2611.38127)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`430ac4ff04d8b11e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_conus_vec_nsi.py`](src/verify_conus_vec_nsi.py), [`lean/ConusVecNsi.lean`](lean/ConusVecNsi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ch. M. Benavides, C. S. Muñoz-López, B. C. Canas et al. ([arXiv:2611.38127](https://arxiv.org/abs/2611.38127), *Count-Model Validation and Vector NSI Inference with Public CONUS+ Reactor Spectra*) study Count-Model Validation and Vector NSI Inference with Public CONUS+ Reactor Spectra.

## Our Verified Contribution

1. **Universal Reactor-On Event Partition proving total germanium-detector counts `tot = sig + bkg` combining CEνNS signal `sig` and reactor-off background `1 <= bkg` satisfy `sig < tot` and `tot - sig = bkg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CONUS+ Reactor CEνNS Signal-Plus-Background Count Conservation) (Python `0/0/0`, `430ac4ff04d8b11e`):** exact-Q/integer verification.
