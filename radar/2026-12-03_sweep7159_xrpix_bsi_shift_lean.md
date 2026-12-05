# Sweep #7159 — Analysis of the Origin of the Peak Shift under Back-side Illumination in the SOI Pixel Detector XRPIX: Constructive Lean 4 Universal BSI Charge-Loss Shift proving back-side-illuminated measured peak `1 <= eBsi` strictly below nominal X-ray line energy `eNom` (`eBsi < eNom`) produces positive downward peak shift `eNom - eBsi` with `1 ≤ eNom - eBsi`, `eNom - eBsi < eNom`, and `(eNom - eBsi) + eBsi = eNom`. (`arXiv:2611.36922`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Fumiya Shiga, Takayoshi Kohmura, Yuusuke Uchida et al. ([arXiv:2611.36922](https://arxiv.org/abs/2611.36922))
- **Contribution:** `contributions/2026-12-04_xrpix-bsi-shift-lean` (#6897)
- **Verification:** Python `0/0/0` (`773ae1e660f9711b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal BSI Charge-Loss Shift proving back-side-illuminated measured peak `1 <= eBsi` strictly below nominal X-ray line energy `eNom` (`eBsi < eNom`) produces positive downward peak shift `eNom - eBsi` with `1 ≤ eNom - eBsi`, `eNom - eBsi < eNom`, and `(eNom - eBsi) + eBsi = eNom`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (XRPIX Back-Side-Illumination Spectral-Peak Charge-Loss Shift Identity) (`0/0/0`):** exact arithmetic audit (`773ae1e660f9711b`).
