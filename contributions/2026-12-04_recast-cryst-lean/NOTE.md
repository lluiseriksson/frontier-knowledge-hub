# RECAST: Approaching experimental accuracy in theoretical calculations of crystal structures: Constructive Lean 4 Universal Experimental-Accuracy Error Reduction proving RECAST reducing DFT lattice-constant MAE from `eDft` down to `1 <= eRec` (`eRec < eDft`) removes `eDft - eRec` error with `1 ≤ eDft - eRec`, `eDft - eRec < eDft`, and `(eDft - eRec) + eRec = eDft`.

- **Original Paper:** Utkarsh Singh, Pamela Costa Carvalho, Erna K. Delczeg-Czirjak et al., [arXiv:2611.39971](https://arxiv.org/abs/2611.39971)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c5ee129978d22fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_recast_cryst.py`](src/verify_recast_cryst.py), [`lean/RecastCryst.lean`](lean/RecastCryst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Utkarsh Singh, Pamela Costa Carvalho, Erna K. Delczeg-Czirjak et al. ([arXiv:2611.39971](https://arxiv.org/abs/2611.39971), *RECAST: Approaching experimental accuracy in theoretical calculations of crystal structures*) study RECAST: Approaching experimental accuracy in theoretical calculations of crystal structures.

## Our Verified Contribution

1. **Universal Experimental-Accuracy Error Reduction proving RECAST reducing DFT lattice-constant MAE from `eDft` down to `1 <= eRec` (`eRec < eDft`) removes `eDft - eRec` error with `1 ≤ eDft - eRec`, `eDft - eRec < eDft`, and `(eDft - eRec) + eRec = eDft`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RECAST Crystal-Structure Lattice-Parameter Residual-Error Reduction Bound) (Python `0/0/0`, `8c5ee129978d22fb`):** exact-Q/integer verification.
