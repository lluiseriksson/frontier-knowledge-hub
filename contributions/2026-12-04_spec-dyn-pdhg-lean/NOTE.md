# Spectral Prioritized Dynamic PDHG: Constructive Lean 4 Universal Primal-Dual Contraction Margin proving dynamically prioritized residual `rNew < rOld` achieves strictly positive contraction gain `1 <= rOld - rNew` with exact conservation `rNew + (rOld - rNew) = rOld`

- **Original Paper:** Hung Gia Pham, Hung The Tran, [arXiv:2612.05025](https://arxiv.org/abs/2612.05025)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da94f16392241abe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spec_dyn_pdhg.py`](src/verify_spec_dyn_pdhg.py), [`lean/SpecDynPdhg.lean`](lean/SpecDynPdhg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hung Gia Pham, Hung The Tran ([arXiv:2612.05025](https://arxiv.org/abs/2612.05025), *Spectral Prioritized Dynamic PDHG*) study Spectral Prioritized Dynamic PDHG.

## Our Verified Contribution

1. **Universal Primal-Dual Contraction Margin proving dynamically prioritized residual `rNew < rOld` achieves strictly positive contraction gain `1 <= rOld - rNew` with exact conservation `rNew + (rOld - rNew) = rOld` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spectral Prioritized Dynamic-PDHG Residual-Contraction Law) (Python `0/0/0`, `da94f16392241abe`):** exact-Q/integer verification.
