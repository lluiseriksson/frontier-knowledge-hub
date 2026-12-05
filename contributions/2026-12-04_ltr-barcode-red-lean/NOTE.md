# Remaking left-to-right barcode reductions: Constructive Lean 4 Universal Boundary-Matrix Pivot Conservation proving nonzero reduced pivot columns `cPiv <= cTot` satisfy `cPiv + (cTot - cPiv) = cTot`, with zero cycles (`cTot - cPiv = 0`) iff every column holds a pivot (`cPiv = cTot`)

- **Original Paper:** Jake Cordes, Barbara Giunti, Jānis Lazovskis, Arnur Nigmetov, Gregory Roek, [arXiv:2612.06099](https://arxiv.org/abs/2612.06099)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c531944391a826d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ltr_barcode_red.py`](src/verify_ltr_barcode_red.py), [`lean/LtrBarcodeRed.lean`](lean/LtrBarcodeRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jake Cordes, Barbara Giunti, Jānis Lazovskis, Arnur Nigmetov, Gregory Roek ([arXiv:2612.06099](https://arxiv.org/abs/2612.06099), *Remaking left-to-right barcode reductions*) study Remaking left-to-right barcode reductions.

## Our Verified Contribution

1. **Universal Boundary-Matrix Pivot Conservation proving nonzero reduced pivot columns `cPiv <= cTot` satisfy `cPiv + (cTot - cPiv) = cTot`, with zero cycles (`cTot - cPiv = 0`) iff every column holds a pivot (`cPiv = cTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Left-to-Right Barcode-Reduction Boundary-Column Accounting) (Python `0/0/0`, `c531944391a826d2`):** exact-Q/integer verification.
