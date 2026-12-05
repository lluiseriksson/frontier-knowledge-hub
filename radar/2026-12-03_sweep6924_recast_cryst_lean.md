# Sweep #6924 — RECAST: Approaching experimental accuracy in theoretical calculations of crystal structures: Constructive Lean 4 Universal Experimental-Accuracy Error Reduction proving RECAST reducing DFT lattice-constant MAE from `eDft` down to `1 <= eRec` (`eRec < eDft`) removes `eDft - eRec` error with `1 ≤ eDft - eRec`, `eDft - eRec < eDft`, and `(eDft - eRec) + eRec = eDft`. (`arXiv:2611.39971`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Utkarsh Singh, Pamela Costa Carvalho, Erna K. Delczeg-Czirjak et al. ([arXiv:2611.39971](https://arxiv.org/abs/2611.39971))
- **Contribution:** `contributions/2026-12-04_recast-cryst-lean` (#6663)
- **Verification:** Python `0/0/0` (`8c5ee129978d22fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Experimental-Accuracy Error Reduction proving RECAST reducing DFT lattice-constant MAE from `eDft` down to `1 <= eRec` (`eRec < eDft`) removes `eDft - eRec` error with `1 ≤ eDft - eRec`, `eDft - eRec < eDft`, and `(eDft - eRec) + eRec = eDft`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RECAST Crystal-Structure Lattice-Parameter Residual-Error Reduction Bound) (`0/0/0`):** exact arithmetic audit (`8c5ee129978d22fb`).
