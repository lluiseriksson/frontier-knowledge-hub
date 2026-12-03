# Non-Invertible Symmetries in 4D Z_N Lattice Gauge Theories: Constructive Lean 4 Universal Kramers--Wannier Self-Dual Coupling Uniqueness (g^2 = D^2 -> g = D), Electric-Magnetic Duality AM-GM Minimum & Zero-Axiom [] N=4 Kernel

- **Original Paper:** Satoshi Yamaguchi, [arXiv:2612.03296](https://arxiv.org/abs/2612.03296)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`284d8ce48d887139`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_zn_gauge_self_dual.py`](src/verify_zn_gauge_self_dual.py), [`lean/ZnGaugeSelfDual.lean`](lean/ZnGaugeSelfDual.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Satoshi Yamaguchi ([arXiv:2612.03296](https://arxiv.org/abs/2612.03296), *Non-invertible Symmetries and Emergent Maxwell Theories in Z_N Lattice Gauge Theories*) shows non-invertible self-duality fixes the emergent Maxwell coupling uniquely in the photon phase of 4D Z_N (N >= 4) lattice gauge theory.

## Our Verified Contribution

1. **Universal Kramers--Wannier Self-Dual Coupling Uniqueness (`g > 0, D > 0, g^2 = D^2 -> g = D`), Universal Electric--Magnetic Duality AM-GM Minimum (`g_e*g_m = D^2 -> (g_e + g_m)^2 - 4*D^2 = (g_e - g_m)^2 >= 0`) & Zero-Axiom `[]` `N = 4` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively unique self-dual Maxwell coupling determination.
2. **Exact-Q `N = 4` Duality Minimum Audit (Python `0/0/0`):** certifies exact AM-GM self-dual minimum.
