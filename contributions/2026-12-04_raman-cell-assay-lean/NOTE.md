# Raman-Guided Assay Selection for Cell Culture Monitoring and Batch-Record Reconstruction: Constructive Lean 4 Universal Selective-Assay Savings proving replacing `nSkip >= 1` destructive offline assays (`nSel + nSkip = nFull`) with inline Raman spectroscopy strictly lowers wet-lab assay cost `nSel * cAssay < nFull * cAssay` for `cAssay >= 1`

- **Original Paper:** Johnny Peng, Thanh Tung Khuat, Ellen Otte, Katarzyna Musial, Bogdan Gabrys, [arXiv:2612.05477](https://arxiv.org/abs/2612.05477)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`086b6bcc272468d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_raman_cell_assay.py`](src/verify_raman_cell_assay.py), [`lean/RamanCellAssay.lean`](lean/RamanCellAssay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Johnny Peng, Thanh Tung Khuat, Ellen Otte, Katarzyna Musial, Bogdan Gabrys ([arXiv:2612.05477](https://arxiv.org/abs/2612.05477), *Raman-Guided Assay Selection for Cell Culture Monitoring and Batch-Record Reconstruction*) study Raman-Guided Assay Selection for Cell Culture Monitoring and Batch-Record Reconstruction.

## Our Verified Contribution

1. **Universal Selective-Assay Savings proving replacing `nSkip >= 1` destructive offline assays (`nSel + nSkip = nFull`) with inline Raman spectroscopy strictly lowers wet-lab assay cost `nSel * cAssay < nFull * cAssay` for `cAssay >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Raman-Guided Cell-Culture Selective-Assay Wet-Lab Cost Savings Bound) (Python `0/0/0`, `086b6bcc272468d1`):** exact-Q/integer verification.
