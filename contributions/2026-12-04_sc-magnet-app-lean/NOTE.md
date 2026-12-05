# Special Applications of Superconducting Magnets: Constructive Lean 4 Universal Quench-Safety Current Margin proving operating a superconducting coil at `1 <= iOp` below critical current `iCrit` (`iOp < iCrit`) guarantees positive margin `1 ≤ iCrit - iOp`, `iCrit - iOp < iCrit`, and `(iCrit - iOp) + iOp = iCrit`.

- **Original Paper:** Enrico Felcini, [arXiv:2611.41369](https://arxiv.org/abs/2611.41369)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f94b5a9683c234ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sc_magnet_app.py`](src/verify_sc_magnet_app.py), [`lean/ScMagnetApp.lean`](lean/ScMagnetApp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enrico Felcini ([arXiv:2611.41369](https://arxiv.org/abs/2611.41369), *Special Applications of Superconducting Magnets*) study Special Applications of Superconducting Magnets.

## Our Verified Contribution

1. **Universal Quench-Safety Current Margin proving operating a superconducting coil at `1 <= iOp` below critical current `iCrit` (`iOp < iCrit`) guarantees positive margin `1 ≤ iCrit - iOp`, `iCrit - iOp < iCrit`, and `(iCrit - iOp) + iOp = iCrit`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Superconducting-Magnet Critical-Current Load-Line Safety Margin) (Python `0/0/0`, `f94b5a9683c234ef`):** exact-Q/integer verification.
