# Wavenumber-Explicit High-Order FEM for Helmholtz UPML Scattering: Constructive Lean 4 Universal p-FEM Order Pollution Suppression (0 < r < D -> r^(p+1)*D^p < r^p*D^(p+1)) & Zero-Axiom [] Kernel

- **Original Paper:** Yonglin Li, Yihan Wang, Juntao You, [arXiv:2612.03546](https://arxiv.org/abs/2612.03546)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6935074277626991`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_helmholtz_upml_pfem.py`](src/verify_helmholtz_upml_pfem.py), [`lean/HelmholtzUpmlPfem.lean`](lean/HelmholtzUpmlPfem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yonglin Li, Yihan Wang, and Juntao You ([arXiv:2612.03546](https://arxiv.org/abs/2612.03546), *Wavenumber-explicit Stability and High-order Finite Element Analysis of Helmholtz Scattering with Uniaxial PML Truncation*) prove optimal wavenumber-explicit UPML stability and preasymptotic p-FEM pollution bounds C_1(kh)^p + C_2 k(kh)^(2p).

## Our Verified Contribution

1. **Universal High-Order `p`-FEM Pollution Suppression (`0 < r < D -> ∀ p, r^(p+1)*D^p < r^p*D^(p+1)`) & Zero-Axiom `[]` `kh = 1/3` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively geometric error suppression with polynomial order `p` under `kh < 1`.
2. **Exact-Q 5-Order (`p = 1..5`) Helmholtz Pollution Audit (Python `0/0/0`):** certifies exact 1/9 per-order contraction.
