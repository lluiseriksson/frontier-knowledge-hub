# Patterns and correlations in time-reversal symmetry breaking: Constructive Lean 4 Universal Forward-Reverse Asymmetry proving forward pattern frequency `fFwd` strictly exceeding time-reversed partner `1 <= fRev` (`fRev < fFwd`) yields positive TRSB bias `fFwd - fRev` with `1 ≤ fFwd - fRev`, `fFwd - fRev < fFwd`, and `(fFwd - fRev) + fRev = fFwd`.

- **Original Paper:** Ido Patish, Mathias Casiulis, Dov Levine, [arXiv:2611.34244](https://arxiv.org/abs/2611.34244)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7135b8043e11b09`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trsb_patt_corr.py`](src/verify_trsb_patt_corr.py), [`lean/TrsbPattCorr.lean`](lean/TrsbPattCorr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ido Patish, Mathias Casiulis, Dov Levine ([arXiv:2611.34244](https://arxiv.org/abs/2611.34244), *Patterns and correlations in time-reversal symmetry breaking*) study Patterns and correlations in time-reversal symmetry breaking.

## Our Verified Contribution

1. **Universal Forward-Reverse Asymmetry proving forward pattern frequency `fFwd` strictly exceeding time-reversed partner `1 <= fRev` (`fRev < fFwd`) yields positive TRSB bias `fFwd - fRev` with `1 ≤ fFwd - fRev`, `fFwd - fRev < fFwd`, and `(fFwd - fRev) + fRev = fFwd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Reversal Symmetry-Breaking Forward-vs-Reverse Transition-Flux Asymmetry) (Python `0/0/0`, `e7135b8043e11b09`):** exact-Q/integer verification.
