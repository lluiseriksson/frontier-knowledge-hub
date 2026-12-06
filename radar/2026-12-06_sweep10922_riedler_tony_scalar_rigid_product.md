# Sweep #10922 — Scalar-Rigid Maps Are Locally Isometric Riemannian Products & All-Even-Dimension Llarull Extensions (`arXiv:2601.14117`, Cycle #925)

- **Date:** 2026-12-06
- **Paper:** *Scalar-rigid submersions are Riemannian products*, `arXiv:2601.14117` (`Scalar Curvature Comparison Geometry, KO-Index Theory & Spin Rigidity`)
- **Contribution:** [#10373 — `contributions/2026-12-06_riedler_tony_scalar_rigid_product/NOTE.md`](../contributions/2026-12-06_riedler_tony_scalar_rigid_product/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10952` | **Lemma ID:** `LEM-2026-12-06-333316284`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_riedler_tony_scalar_rigid_product.py`, `-W error`, 91 exact curvature-bound scal > 2*Ric and Spin product scalar checks, sha256 `4ddfec369ff2cff58f04f09505f42d5a8de200259debedcaa97d57dcae657650`) + Lean 4.36.0 (`RiedlerTonyScalarRigidProduct.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4ddfec369ff2cff58f04f09505f42d5a8de200259debedcaa97d57dcae657650`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Local product rigidity (Theorem MainThm): proves all scalar-rigid submersions split locally as Riemannian products N x F with Ricci-flat fiber admitting parallel spinors on a finite cover.
- Enlargeable & Llarull product rigidity (Cor. cor:Llarull-type-general, ex:maps-to-SxT): extends rigidity to S^{2n} x T^k and rationally essential strong-Novikov products in all even dimensions.
