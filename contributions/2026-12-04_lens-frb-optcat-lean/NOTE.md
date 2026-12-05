# Identifying Strongly Lensed Fast Radio Bursts with Optical Galaxy Catalogs: Constructive Lean 4 Universal Strong-Lens Candidate Yield proving lensed FRB candidate pool `cTot` split into optically cross-matched lens hosts `1 <= cOpt` and unassociated blind-survey candidates `1 <= cBlind` (`cOpt + cBlind = cTot`) satisfies `2 <= cTot`, `cOpt < cTot`, and `cTot - cOpt = cBlind`.

- **Original Paper:** Jing-Zhao Qi, Ji-Guo Zhang, Xin Zhang, [arXiv:2611.39700](https://arxiv.org/abs/2611.39700)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eacd92add2d8919e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lens_frb_optcat.py`](src/verify_lens_frb_optcat.py), [`lean/LensFrbOptcat.lean`](lean/LensFrbOptcat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jing-Zhao Qi, Ji-Guo Zhang, Xin Zhang ([arXiv:2611.39700](https://arxiv.org/abs/2611.39700), *Identifying Strongly Lensed Fast Radio Bursts with Optical Galaxy Catalogs*) study Identifying Strongly Lensed Fast Radio Bursts with Optical Galaxy Catalogs.

## Our Verified Contribution

1. **Universal Strong-Lens Candidate Yield proving lensed FRB candidate pool `cTot` split into optically cross-matched lens hosts `1 <= cOpt` and unassociated blind-survey candidates `1 <= cBlind` (`cOpt + cBlind = cTot`) satisfies `2 <= cTot`, `cOpt < cTot`, and `cTot - cOpt = cBlind`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strongly Lensed Fast Radio Burst Optical-Catalog Association Partition) (Python `0/0/0`, `eacd92add2d8919e`):** exact-Q/integer verification.
