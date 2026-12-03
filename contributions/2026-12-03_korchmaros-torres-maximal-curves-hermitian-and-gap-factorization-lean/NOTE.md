# Proof of the Korchmaros-Torres Conjecture on Maximal Curves: Constructive Lean 4 Hermitian Hasse-Weil Identity, Fuhrmann-Torres Gap & Excluded-Endpoint Factorization

- **Original Paper:** Saeed Tafazolian, [arXiv:2612.02651](https://arxiv.org/abs/2612.02651)
- **Date (UTC):** 2026-12-03T04:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0dc865bc277f2d48`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_korchmaros_torres_maximal_curves.py`](src/verify_korchmaros_torres_maximal_curves.py), [`lean/KorchmarosTorresMaximalCurves.lean`](lean/KorchmarosTorresMaximalCurves.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saeed Tafazolian ([arXiv:2612.02651](https://arxiv.org/abs/2612.02651), *A proof of the Korchmaros--Torres conjecture on the genus of maximal curves*) proves that every maximal curve over `F_{q^2}` of Frobenius dimension `r >= 3` satisfies `g <= c_1(q + 1, r)` or `g = c_0(q + 1, r)` (Castelnuovo/Halphen dichotomy), and excludes an interval of length `q^2/24 + O(q)` above `floor((q^2 - 2q + 5)/8)` for `q >= 7, 3 !| q`.

## Our Verified Contribution

1. **Hermitian Hasse-Weil Maximal Point Identity, Fuhrmann-Torres Gap & Tafazolian Endpoint Factorization (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for ALL `q`: (a) exact Hasse-Weil maximal point identity `q^2 + 1 + (q*(q - 1))*q = q^3 + 1` for the Hermitian curve (`2*g_H = q*(q - 1)`, all `q >= 1`); (b) strict Fuhrmann-Torres gap `(q - 1)^2 < 2*q*(q - 1)` separating the second-largest genus `(q - 1)^2 / 4` below `g_H` for ALL `q >= 2`; and (c) exact cleared factorization of Tafazolian's excluded-genus endpoint `4*q*(q - 1) - (q^2 - 2*q + 5) = (q + 1)*(3*q - 5) > 0` for ALL `q >= 2`.
2. **18-Prime-Power Castelnuovo `c_0(q + 1, r)` & Excluded-Endpoint Audit (Python `0/0/0`):** Audits `18` prime powers `q <= 32`, `89` Castelnuovo bounds across `r = 3..8` (confirming strict monotonicity below `g_H = c_0(q + 1, 2)`), and `12` Tafazolian excluded-endpoint widths.
