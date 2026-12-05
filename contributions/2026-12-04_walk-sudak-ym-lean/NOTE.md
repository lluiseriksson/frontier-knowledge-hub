# Walking Sudakov with running coupling: adjoint scalar YM. I: Constructive Lean 4 Universal Sudakov-Exponent Split proving running-coupling Sudakov exponent magnitude `sTot` decomposed into double-log cusp anomalous dimension `sCusp` and single-log collinear anomalous dimension `1 <= sColl` (`sCusp + sColl = sTot`) satisfies `sCusp < sTot` and `sTot - sCusp = sColl`.

- **Original Paper:** A.V. Belitsky, L.V. Bork, A.A. Zhukov, [arXiv:2611.38820](https://arxiv.org/abs/2611.38820)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2907c5aa6095a814`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_walk_sudak_ym.py`](src/verify_walk_sudak_ym.py), [`lean/WalkSudakYm.lean`](lean/WalkSudakYm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A.V. Belitsky, L.V. Bork, A.A. Zhukov ([arXiv:2611.38820](https://arxiv.org/abs/2611.38820), *Walking Sudakov with running coupling: adjoint scalar YM. I*) study Walking Sudakov with running coupling: adjoint scalar YM. I.

## Our Verified Contribution

1. **Universal Sudakov-Exponent Split proving running-coupling Sudakov exponent magnitude `sTot` decomposed into double-log cusp anomalous dimension `sCusp` and single-log collinear anomalous dimension `1 <= sColl` (`sCusp + sColl = sTot`) satisfies `sCusp < sTot` and `sTot - sCusp = sColl`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adjoint-Scalar YM Walking-Sudakov Cusp-vs-Collinear Anomalous-Dimension Split) (Python `0/0/0`, `2907c5aa6095a814`):** exact-Q/integer verification.
