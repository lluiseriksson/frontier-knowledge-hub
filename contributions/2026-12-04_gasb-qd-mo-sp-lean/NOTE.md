# Magneto-optical spectroscopy of (In)GaSb/AlGaSb quantum dots: Constructive Lean 4 Universal Zeeman Doublet Separation proving symmetric magnetic shift `1 <= z` (`z < e0`) around zero-field transition `e0` yields lower/upper branches `(e0 - z) < (e0 + z)` separated by `(e0 + z) - (e0 - z) = 2 * z`.

- **Original Paper:** Giulio Barbieri, José Manuel Llorens, Abhiroop Chellu et al., [arXiv:2611.37677](https://arxiv.org/abs/2611.37677)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`426f64353ebb2f1a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gasb_qd_mo_sp.py`](src/verify_gasb_qd_mo_sp.py), [`lean/GasbQdMoSp.lean`](lean/GasbQdMoSp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giulio Barbieri, José Manuel Llorens, Abhiroop Chellu et al. ([arXiv:2611.37677](https://arxiv.org/abs/2611.37677), *Magneto-optical spectroscopy of (In)GaSb/AlGaSb quantum dots*) study Magneto-optical spectroscopy of (In)GaSb/AlGaSb quantum dots.

## Our Verified Contribution

1. **Universal Zeeman Doublet Separation proving symmetric magnetic shift `1 <= z` (`z < e0`) around zero-field transition `e0` yields lower/upper branches `(e0 - z) < (e0 + z)` separated by `(e0 + z) - (e0 - z) = 2 * z`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit ((In)GaSb/AlGaSb Quantum-Dot Zeeman Doublet Symmetric-Splitting Identity) (Python `0/0/0`, `426f64353ebb2f1a`):** exact-Q/integer verification.
