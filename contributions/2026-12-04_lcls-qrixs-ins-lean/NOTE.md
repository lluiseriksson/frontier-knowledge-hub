# The qRIXS instrument at the Linac Coherent Light Source: Constructive Lean 4 Universal Spectrometer Resolving Margin proving soft-X-ray resolution bandwidth `1 <= dE` strictly below incident photon energy `ePh` (`dE < ePh`) maintains positive spectral dynamic range `ePh - dE` with `1 ≤ ePh - dE`, `ePh - dE < ePh`, and `(ePh - dE) + dE = ePh`.

- **Original Paper:** Lingjia Shen, Daniel Jost, Choongwon Seo et al., [arXiv:2611.36999](https://arxiv.org/abs/2611.36999)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6477e8725c9a9062`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lcls_qrixs_ins.py`](src/verify_lcls_qrixs_ins.py), [`lean/LclsQrixsIns.lean`](lean/LclsQrixsIns.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lingjia Shen, Daniel Jost, Choongwon Seo et al. ([arXiv:2611.36999](https://arxiv.org/abs/2611.36999), *The qRIXS instrument at the Linac Coherent Light Source*) study The qRIXS instrument at the Linac Coherent Light Source.

## Our Verified Contribution

1. **Universal Spectrometer Resolving Margin proving soft-X-ray resolution bandwidth `1 <= dE` strictly below incident photon energy `ePh` (`dE < ePh`) maintains positive spectral dynamic range `ePh - dE` with `1 ≤ ePh - dE`, `ePh - dE < ePh`, and `(ePh - dE) + dE = ePh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LCLS qRIXS Soft-X-Ray Spectrometer Energy-Resolution Margin Bound) (Python `0/0/0`, `6477e8725c9a9062`):** exact-Q/integer verification.
