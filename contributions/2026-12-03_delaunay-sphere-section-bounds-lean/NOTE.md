# Restricted Delaunay Triangulations via Sphere Sections: Constructive Lean 4 Universal Sphere-Section Sagitta Identity R^2 - h^2 = s(2R - s), Unit-Square Circumcircle Formula & Zero-Axiom [] Delaunay Edge-Flip Kernel

- **Original Paper:** Marc Khoury, [arXiv:2612.03191](https://arxiv.org/abs/2612.03191)
- **Date (UTC):** 2026-12-03T11:43:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ecb500b243e7390f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_delaunay_sphere_section_bounds.py`](src/verify_delaunay_sphere_section_bounds.py), [`lean/DelaunaySphereSectionBounds.lean`](lean/DelaunaySphereSectionBounds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marc Khoury ([arXiv:2612.03191](https://arxiv.org/abs/2612.03191), *Improved Sampling Bounds for Restricted Delaunay Triangulations via Sphere Sections*) improves sampling-density guarantees for homeomorphic restricted Delaunay triangulations via sphere-section geometry.

## Our Verified Contribution

1. **Universal Sphere-Section Sagitta Identity `R^2 - h^2 = s*(2*R - s) >= 0` (`s = R - h`), Universal Unit-Square Circumcircle Defect `4*(px(px-1) + py(py-1))` & Zero-Axiom `[]` `3x3` In-Circle Determinant Edge-Flip (`+24 -> -24`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively core sphere-section and Delaunay empty-circle predicates.
2. **Sphere-Section Sagitta Grid, Unit-Square Cocircularity & Diamond Delaunay Edge-Flip Audit (Python `0/0/0`):** certifies exact rational in-circle sign reversal.
