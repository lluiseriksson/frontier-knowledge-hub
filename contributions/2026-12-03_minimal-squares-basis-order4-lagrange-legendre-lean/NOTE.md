# Minimal Asymptotic Order-4 Basis of Squares: Constructive Lean 4 Universal Mod-8 Legendre Obstruction, Brahmagupta Law & Zero-Axiom [] Lagrange 0..64 Kernel

- **Original Paper:** Shi-Qiang Chen, [arXiv:2612.03800](https://arxiv.org/abs/2612.03800)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6fe12fef2c45d54`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_minimal_squares_basis_order4.py`](src/verify_minimal_squares_basis_order4.py), [`lean/MinimalSquaresBasisOrder4.lean`](lean/MinimalSquaresBasisOrder4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shi-Qiang Chen ([arXiv:2612.03800](https://arxiv.org/abs/2612.03800), *A minimal asymptotic basis of order four consisting of squares*) proves the existence of a minimal asymptotic basis of order four contained in the set of all squares.

## Our Verified Contribution

1. **Universal Mod-8 Legendre Three-Square Obstruction `(x^2+y^2+z^2) % 8 != 7`, Universal Two-Square Composition & Zero-Axiom `[]` Lagrange 0..64 + Essentiality-of-1 Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that no sum of 3 integer squares equals `7 mod 8`, proves universal two-square composition, and kernel-certifies Lagrange 4-square representations for `0..64` together with strict essentiality of `1` for `7`.
2. **Exhaustive `0..1000` Lagrange 4-Square, Legendre 3-Square & Euler Quaternion Identity Audit (Python `0/0/0`):** confirms 1001/1001 4-square coverage, 100% exact Legendre `4^a(8b+7)` characterization, and 25-pair Euler 4-square norm multiplicativity.
