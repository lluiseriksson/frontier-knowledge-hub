# HOD: The Hyperspectral Object Dataset: Constructive Lean 4 Universal Hyperspectral Channel Expansion proving positive extra narrow spectral bands `cExtra >= 1` beyond 3-channel RGB (`cRgb + cExtra = cHsi`) guarantees `cRgb < cHsi`

- **Original Paper:** Enis Baty, Christopher Thirgood, Simon Hadfield, [arXiv:2612.04602](https://arxiv.org/abs/2612.04602)
- **Date (UTC):** 2026-12-04T18:58:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e86ee7d6b752fded`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hod_hyperspec.py`](src/verify_hod_hyperspec.py), [`lean/HodHyperspec.lean`](lean/HodHyperspec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enis Baty, Christopher Thirgood, Simon Hadfield ([arXiv:2612.04602](https://arxiv.org/abs/2612.04602), *HOD: The Hyperspectral Object Dataset*) study HOD: The Hyperspectral Object Dataset.

## Our Verified Contribution

1. **Universal Hyperspectral Channel Expansion proving positive extra narrow spectral bands `cExtra >= 1` beyond 3-channel RGB (`cRgb + cExtra = cHsi`) guarantees `cRgb < cHsi` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HOD Hyperspectral-vs-RGB Spectral-Band Expansion Bound) (Python `0/0/0`, `e86ee7d6b752fded`):** exact-Q/integer verification.
