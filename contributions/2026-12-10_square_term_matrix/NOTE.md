# Undecidability of the Square Term Matrix Problem (`arXiv:2612.09162`)

- **Cycle:** `#3056` | **Contrib:** `#24571` | **Sweep:** `#27292`
- **Opportunity ID:** `OPP-2026-12-10-27197`
- **Domain:** `Logic & Computational Complexity (math.LO; cs.CC)`
- **Python Verifier (`-W error`):** [`verify_square_term_matrix.py`](./verify_square_term_matrix.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=83b09c52b93280235a0b377bcb3d54cd4e6ffdc3870402366f9830f590abfa06`
- **Lean 4.36.0 Module:** [`SquareTermMatrix.lean`](./SquareTermMatrix.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Latin-square column bijectivity C(i,j,k) = (j,D(i,j),k), marker map M bijectivity over Z/5Z^3 (eq:mark), F_5 affine determinant bijectivity prop:linear, and group word laws eq:laws.

- Verified 3 exact finite-algebraic suites confirming C triple bijectivity on Z/3Z^3, affine F_5 determinant separation, and marker map M bijection on Z/5Z^3
- Formalized 20 Init-only Lean 4.36.0 theorems including cramer_x_elimination, cramer_y_elimination, and det_multiplicative_scalar (ALL_ZERO_BAD)
