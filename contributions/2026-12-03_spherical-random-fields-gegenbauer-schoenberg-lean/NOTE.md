# Algebraic Spectral Representation of Spherical Random Fields: Constructive Lean 4 Universal S^3 Gegenbauer U_2/U_3 ODEs, S^2/S^3 Harmonic Multiplicity & Zero-Axiom [] Schoenberg PSD Kernel

- **Original Paper:** Simmaco Di Lillo, [arXiv:2612.03761](https://arxiv.org/abs/2612.03761)
- **Date (UTC):** 2026-12-03T09:22:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aaf82da5f028844f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spherical_random_fields_gegenbauer.py`](src/verify_spherical_random_fields_gegenbauer.py), [`lean/SphericalRandomFieldsGegenbauer.lean`](lean/SphericalRandomFieldsGegenbauer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simmaco Di Lillo ([arXiv:2612.03761](https://arxiv.org/abs/2612.03761), *Algebraic spectral representation of spherical random fields*) develops algebraic spectral representations for isotropic spherical random fields via Gegenbauer / spherical harmonic expansions.

## Our Verified Contribution

1. **Universal `S^3` Gegenbauer `U_2/U_3` ODE Identities, Universal `S^2/S^3` Spherical-Harmonic Multiplicity `2l+1` & `(l+1)^2` Binomial Laws & Zero-Axiom `[]` `S^2` Schoenberg `P_2` PSD Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `(1-x^2)U_n'' - 3xU_n' + n(n+2)U_n = 0` for `n = 2, 3`, proves exact cleared binomial harmonic multiplicities for `S^2` and `S^3`, and certifies positive Schoenberg determinant `det(50*K) = 64800 >= 0` with zero axioms.
2. **`S^2..S^5` Gegenbauer Normalization, `S^3` ODE (`n=0..5`) & Rational `S^2` Schoenberg PSD Audit (Python `0/0/0`):** certifies exact boundary values `C_n^(lam)(1) = C(n+2*lam-1, n)` and exact PSD covariance matrix.
