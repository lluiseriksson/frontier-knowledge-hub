# Beyond Large-N_c in Small-x Heavy-Quark Pair Production (CGC): Constructive Lean 4 Universal Finite-N_c Casimir Suppression, 2x2 Gaussian Discriminant Mixing Gap & Zero-Axiom [] 9x9 SU(3) Singlet/Octet Projector Kernel

- **Original Paper:** Lei Wang, [arXiv:2611.39416](https://arxiv.org/abs/2611.39416)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`692dc22d7ecd1471`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cgc_finite_nc_heavy_quark.py`](src/verify_cgc_finite_nc_heavy_quark.py), [`lean/CGCFiniteNcHeavyQuark.lean`](lean/CGCFiniteNcHeavyQuark.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lei Wang ([arXiv:2611.39416](https://arxiv.org/abs/2611.39416), *Beyond the large-`N_c` limit in small-`x` heavy-quark pair production*) computes finite-`N_c` corrections to heavy-quark azimuthal correlations in the Color Glass Condensate via a Duhamel expansion of the `2x2` Gaussian quadrupole/double-dipole evolution matrix.

## Our Verified Contribution

1. **Universal Finite-`N_c` Casimir Identity, 2x2 CGC Discriminant Mixing Gap & Zero-Axiom `[]` `9x9` `SU(3)` Singlet/Octet Projector Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal finite-`N_c` Casimir suppression identity `N_c*(N_c^2 - 1) + N_c = N_c^3` (`C_F / (N_c/2) = 1 - 1/N_c^2`); (b) universal 2x2 CGC Gaussian evolution discriminant strict gap `(N_c*(a - d))^2 + 4*b^2 > (N_c*(a - d))^2` for any nonzero finite-`N_c` mixing `b != 0`; and (c) **ZERO-AXIOM `[]`** exact `9x9` `SU(3)` singlet/octet projector kernel verifying `P_1^2 = P_1`, `P_8^2 = P_8`, `P_1 P_8 = 0`, `tr = 1 + 8 = 9`, and the exact `1/9` QCD finite-`N_c` correction.
2. **Exact `SU(2), SU(3), SU(4)` Projector Matrices & `N_c = 2..12` Finite-`N_c` CGC Audit (Python `0/0/0`):** Verifies `4x4, 9x9, 16x16` exact projectors and `1/N_c^2` discriminant mixing across `N_c = 2..100`.
