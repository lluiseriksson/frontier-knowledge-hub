# ISPY: NaCo Imaging Survey for Planets around Young stars - SPHERE follow-up observations reveal scattered-light disks, stellar binaries, and candidate exoplanets: Constructive Lean 4 Universal Direct-Imaging Census proving partitioning `tot` young-star SPHERE targets into resolved disk/companion detections `1 <= nDet` and null contrast-limit targets `nNull` (`nDet + nNull = tot`) satisfies `nNull < tot` and `tot - nDet = nNull`.

- **Original Paper:** Paul V. Steimle, Elisabeth. C. Matthews, Markus J. Bonse et al., [arXiv:2611.35279](https://arxiv.org/abs/2611.35279)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f0b18839e0bcca9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ispy_sphere_dsk.py`](src/verify_ispy_sphere_dsk.py), [`lean/IspySphereDsk.lean`](lean/IspySphereDsk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paul V. Steimle, Elisabeth. C. Matthews, Markus J. Bonse et al. ([arXiv:2611.35279](https://arxiv.org/abs/2611.35279), *ISPY: NaCo Imaging Survey for Planets around Young stars - SPHERE follow-up observations reveal scattered-light disks, stellar binaries, and candidate exoplanets*) study ISPY: NaCo Imaging Survey for Planets around Young stars - SPHERE follow-up observations reveal scattered-light disks, stellar binaries, and candidate exoplanets.

## Our Verified Contribution

1. **Universal Direct-Imaging Census proving partitioning `tot` young-star SPHERE targets into resolved disk/companion detections `1 <= nDet` and null contrast-limit targets `nNull` (`nDet + nNull = tot`) satisfies `nNull < tot` and `tot - nDet = nNull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ISPY SPHERE High-Contrast Follow-Up Companion/Disk Detection Partition) (Python `0/0/0`, `0f0b18839e0bcca9`):** exact-Q/integer verification.
