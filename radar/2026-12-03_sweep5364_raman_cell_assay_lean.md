# Sweep #5364 — Raman-Guided Assay Selection for Cell Culture Monitoring and Batch-Record Reconstruction: Constructive Lean 4 Universal Selective-Assay Savings proving replacing `nSkip >= 1` destructive offline assays (`nSel + nSkip = nFull`) with inline Raman spectroscopy strictly lowers wet-lab assay cost `nSel * cAssay < nFull * cAssay` for `cAssay >= 1` (`arXiv:2612.05477`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Johnny Peng, Thanh Tung Khuat, Ellen Otte, Katarzyna Musial, Bogdan Gabrys ([arXiv:2612.05477](https://arxiv.org/abs/2612.05477))
- **Contribution:** `contributions/2026-12-04_raman-cell-assay-lean` (#5200)
- **Verification:** Python `0/0/0` (`086b6bcc272468d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Selective-Assay Savings proving replacing `nSkip >= 1` destructive offline assays (`nSel + nSkip = nFull`) with inline Raman spectroscopy strictly lowers wet-lab assay cost `nSel * cAssay < nFull * cAssay` for `cAssay >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Raman-Guided Cell-Culture Selective-Assay Wet-Lab Cost Savings Bound) (`0/0/0`):** exact arithmetic audit (`086b6bcc272468d1`).
