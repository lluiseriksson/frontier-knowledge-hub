# A fifth-order conservative Hermite WENO remapping method based on pseudo-time PDEs on deforming meshes: Constructive Lean 4 Universal discrete flux-telescoping conservation proving three-cell conservative remapping with zero boundary fluxes and arbitrary interior numerical fluxes `f1, f2` preserves exact total integral mass (`(u1 - f1) + (u2 - (f2 - f1)) + (u3 + f2) = u1 + u2 + u3`)

- **Original Paper:** Kexin Zhang, Min Zhang, Jianxian Qiu, [arXiv:2612.01124](https://arxiv.org/abs/2612.01124)
- **Date (UTC):** 2026-12-04T09:45:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5286654a670c93f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hweno5_mesh_cons.py`](src/verify_hweno5_mesh_cons.py), [`lean/Hweno5MeshCons.lean`](lean/Hweno5MeshCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kexin Zhang, Min Zhang, Jianxian Qiu ([arXiv:2612.01124](https://arxiv.org/abs/2612.01124), *A fifth-order conservative Hermite WENO remapping method based on pseudo-time PDEs on deforming meshes*) study A fifth-order conservative Hermite WENO remapping method based on pseudo-time PDEs on deforming meshes.

## Our Verified Contribution

1. **Universal discrete flux-telescoping conservation proving three-cell conservative remapping with zero boundary fluxes and arbitrary interior numerical fluxes `f1, f2` preserves exact total integral mass (`(u1 - f1) + (u2 - (f2 - f1)) + (u3 + f2) = u1 + u2 + u3`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Conservative Hermite-WENO Deforming-Mesh Discrete-Mass Conservation) (Python `0/0/0`, `e5286654a670c93f`):** exact-Q/integer verification.
