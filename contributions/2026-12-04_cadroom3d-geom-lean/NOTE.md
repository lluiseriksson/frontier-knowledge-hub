# CADRoom3D: One Image, Shared Geometry, Structured Rooms: Constructive Lean 4 Universal Canonical-Mesh Instancing Savings proving sharing one canonical CAD mesh (`1 <= vMesh` vertices) across `K >= 2` repeated room objects strictly saves `(K - 1) * vMesh` vertices (`vMesh < K * vMesh`)

- **Original Paper:** Can Gümeli, Weihang Li, Luca Collorone, Benjamin Busam, [arXiv:2612.06233](https://arxiv.org/abs/2612.06233)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ffe3d524d5b9d72`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cadroom3d_geom.py`](src/verify_cadroom3d_geom.py), [`lean/Cadroom3dGeom.lean`](lean/Cadroom3dGeom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Can Gümeli, Weihang Li, Luca Collorone, Benjamin Busam ([arXiv:2612.06233](https://arxiv.org/abs/2612.06233), *CADRoom3D: One Image, Shared Geometry, Structured Rooms*) study CADRoom3D: One Image, Shared Geometry, Structured Rooms.

## Our Verified Contribution

1. **Universal Canonical-Mesh Instancing Savings proving sharing one canonical CAD mesh (`1 <= vMesh` vertices) across `K >= 2` repeated room objects strictly saves `(K - 1) * vMesh` vertices (`vMesh < K * vMesh`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CADRoom3D Shared-Geometry Room-Object Instancing Vertex Savings) (Python `0/0/0`, `4ffe3d524d5b9d72`):** exact-Q/integer verification.
