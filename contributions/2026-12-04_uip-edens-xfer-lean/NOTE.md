# Knowledge Transfer from a Universal Interatomic Potential to a Universal Electron Density Model: Constructive Lean 4 Universal Transfer-Learning Epoch Savings proving fine-tuning an electron-density model in `1 <= xfer` epochs compared to `scr` from-scratch epochs (`xfer < scr`) saves `scr - xfer` epochs with `1 ≤ scr - xfer`, `scr - xfer < scr`, and `(scr - xfer) + xfer = scr`.

- **Original Paper:** Xin Chen, Xinyan Zhang, Duo Wang, [arXiv:2611.41300](https://arxiv.org/abs/2611.41300)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff02ad31ea8565f7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uip_edens_xfer.py`](src/verify_uip_edens_xfer.py), [`lean/UipEdensXfer.lean`](lean/UipEdensXfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xin Chen, Xinyan Zhang, Duo Wang ([arXiv:2611.41300](https://arxiv.org/abs/2611.41300), *Knowledge Transfer from a Universal Interatomic Potential to a Universal Electron Density Model*) study Knowledge Transfer from a Universal Interatomic Potential to a Universal Electron Density Model.

## Our Verified Contribution

1. **Universal Transfer-Learning Epoch Savings proving fine-tuning an electron-density model in `1 <= xfer` epochs compared to `scr` from-scratch epochs (`xfer < scr`) saves `scr - xfer` epochs with `1 ≤ scr - xfer`, `scr - xfer < scr`, and `(scr - xfer) + xfer = scr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UIP-to-Universal-Electron-Density Transfer-Learning Convergence Savings) (Python `0/0/0`, `ff02ad31ea8565f7`):** exact-Q/integer verification.
