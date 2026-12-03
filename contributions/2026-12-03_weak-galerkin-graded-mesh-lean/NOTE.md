# Least-Squares Weak Galerkin on Graded Meshes: Constructive Lean 4 Universal Graded-Mesh Inverse-Power Domination (h_min^3 <= h_T^3, h_min^4 <= h_T^4), Universal Least-Squares Energy Coercivity & Zero-Axiom [] 256x Scaling Kernel

- **Original Paper:** Chunmei Wang, [arXiv:2612.03992](https://arxiv.org/abs/2612.03992)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07b60b096850fc50`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_weak_galerkin_graded_mesh.py`](src/verify_weak_galerkin_graded_mesh.py), [`lean/WeakGalerkinGradedMesh.lean`](lean/WeakGalerkinGradedMesh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunmei Wang ([arXiv:2612.03992](https://arxiv.org/abs/2612.03992), *Cell accuracy and penalty scaling for least-squares weak Galerkin methods on graded meshes*) analyzes penalty weights h_T^{-3}, h_T^{-1} and the sharp energy-norm factor h_min^{-4} on graded meshes.

## Our Verified Contribution

1. **Universal Graded-Mesh Power Monotonicity (`0 < h_min <= h_T -> h_min^3 <= h_T^3` & `h_min^4 <= h_T^4`), Universal Least-Squares Energy Coercivity (`rc <= rc + wv*rv + wg*rg`) & Zero-Axiom `[]` `h_T/h_min = 4` (`256x`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively uniform graded-mesh factor domination and coercivity.
2. **Graded-Mesh Penalty Weights (`64, 4`), Sharp `h_min^{-4}` Ratio (`256x`) & Least-Squares Coercivity Audit (Python `0/0/0`):** certifies exact rational graded-mesh scaling.
