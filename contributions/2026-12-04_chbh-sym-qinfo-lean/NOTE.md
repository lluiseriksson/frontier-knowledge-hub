# Symmetry-sensitive quantum information measures in a model of charged black hole evaporation: Constructive Lean 4 Universal Black-Hole-Plus-Radiation Charge Conservation proving remaining black-hole charge `qBH <= qTot` and Hawking radiation charge `qTot - qBH` conserve global U(1) charge `qBH + (qTot - qBH) = qTot`, completing charge evaporation (`qBH = 0`) iff `qTot - qBH = qTot`.

- **Original Paper:** Giuseppe Di Giulio, Thomas Kögel, René Meyer, [arXiv:2612.04483](https://arxiv.org/abs/2612.04483)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f35bcdd0c4e9febb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chbh_sym_qinfo.py`](src/verify_chbh_sym_qinfo.py), [`lean/ChbhSymQinfo.lean`](lean/ChbhSymQinfo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giuseppe Di Giulio, Thomas Kögel, René Meyer ([arXiv:2612.04483](https://arxiv.org/abs/2612.04483), *Symmetry-sensitive quantum information measures in a model of charged black hole evaporation*) study Symmetry-sensitive quantum information measures in a model of charged black hole evaporation.

## Our Verified Contribution

1. **Universal Black-Hole-Plus-Radiation Charge Conservation proving remaining black-hole charge `qBH <= qTot` and Hawking radiation charge `qTot - qBH` conserve global U(1) charge `qBH + (qTot - qBH) = qTot`, completing charge evaporation (`qBH = 0`) iff `qTot - qBH = qTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Charged Black-Hole Evaporation Global U(1) Charge Conservation) (Python `0/0/0`, `f35bcdd0c4e9febb`):** exact-Q/integer verification.
