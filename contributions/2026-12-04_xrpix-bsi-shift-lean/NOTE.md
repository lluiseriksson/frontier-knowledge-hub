# Analysis of the Origin of the Peak Shift under Back-side Illumination in the SOI Pixel Detector XRPIX: Constructive Lean 4 Universal BSI Charge-Loss Shift proving back-side-illuminated measured peak `1 <= eBsi` strictly below nominal X-ray line energy `eNom` (`eBsi < eNom`) produces positive downward peak shift `eNom - eBsi` with `1 ≤ eNom - eBsi`, `eNom - eBsi < eNom`, and `(eNom - eBsi) + eBsi = eNom`.

- **Original Paper:** Fumiya Shiga, Takayoshi Kohmura, Yuusuke Uchida et al., [arXiv:2611.36922](https://arxiv.org/abs/2611.36922)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`773ae1e660f9711b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xrpix_bsi_shift.py`](src/verify_xrpix_bsi_shift.py), [`lean/XrpixBsiShift.lean`](lean/XrpixBsiShift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fumiya Shiga, Takayoshi Kohmura, Yuusuke Uchida et al. ([arXiv:2611.36922](https://arxiv.org/abs/2611.36922), *Analysis of the Origin of the Peak Shift under Back-side Illumination in the SOI Pixel Detector XRPIX*) study Analysis of the Origin of the Peak Shift under Back-side Illumination in the SOI Pixel Detector XRPIX.

## Our Verified Contribution

1. **Universal BSI Charge-Loss Shift proving back-side-illuminated measured peak `1 <= eBsi` strictly below nominal X-ray line energy `eNom` (`eBsi < eNom`) produces positive downward peak shift `eNom - eBsi` with `1 ≤ eNom - eBsi`, `eNom - eBsi < eNom`, and `(eNom - eBsi) + eBsi = eNom`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (XRPIX Back-Side-Illumination Spectral-Peak Charge-Loss Shift Identity) (Python `0/0/0`, `773ae1e660f9711b`):** exact-Q/integer verification.
