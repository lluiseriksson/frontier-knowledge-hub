# Sinc Euclidean Random Matrices & Superradiant Multiplets: Constructive Lean 4 Universal 2-Atom Superradiant/Subradiant Eigenvalue Splitting, Trace Conservation & Strictly Positive Determinant & Zero-Axiom [] Kernel

- **Original Paper:** Giuliano Angelone, Fabio Deelan Cunden, Paolo Facchi, Viviana Viggiano, [arXiv:2612.02936](https://arxiv.org/abs/2612.02936)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a7c981a47630403`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sinc_superradiant_erm.py`](src/verify_sinc_superradiant_erm.py), [`lean/SincSuperradiantErm.lean`](lean/SincSuperradiantErm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giuliano Angelone, Fabio Deelan Cunden, Paolo Facchi, and Viviana Viggiano ([arXiv:2612.02936](https://arxiv.org/abs/2612.02936), *Sinc Euclidean random matrices and superradiant multiplets in dense atomic clouds*) analyze the superradiant multiplet spectrum of dense 3D atomic-cloud sinc decay matrices.

## Our Verified Contribution

1. **Universal 2-Atom Sinc Decay-Matrix Superradiant/Subradiant Splitting (`0 < s < D -> (D+s) + (D-s) = 2*D`, `0 < D-s < D < D+s`, and `det = D^2 - s^2 > 0`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact superradiant enhancement and PSD preservation.
2. **Exact-Q `(s = 3/5 -> lam+ = 8/5, lam- = 2/5, det = 16/25)` Audit (Python `0/0/0`):** certifies exact rational spectrum.
