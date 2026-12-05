# Sweep #10370 — Cartan Matrix Symmetry Criterion via [-1]-Shifted Singular Hochschild Dual (`arXiv:2606.11641`, Cycle #818)

- **Date:** 2026-12-05
- **Paper:** *Singular Hochschild complex and Cartan matrix*, `arXiv:2606.11641` (`Singularity Categories, Singular Hochschild Homology & Cartan Symmetry (15,300 MILESTONE)`)
- **Contribution:** [#9908 — `contributions/2026-12-05_wang_singular_hochschild_cartan/NOTE.md`](../contributions/2026-12-05_wang_singular_hochschild_cartan/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10400` | **Lemma ID:** `LEM-2026-12-05-333316177`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_wang_singular_hochschild_cartan.py`, `-W error`, 31 exact quiver-Cartan/shift-duality/Frobenius checks, sha256 `09748dd1a89d29deb6d8c6cc2795bd23e4e53f4aa794c6f0adcde42e0ce95e4b`) + Lean 4.36.0 (`WangSingularHochschildCartan.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `09748dd1a89d29deb6d8c6cc2795bd23e4e53f4aa794c6f0adcde42e0ce95e4b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- DG enhancement equivalence: identifies Tate-resolution singular Hochschild homology HH^{sg}_*(A) with Hochschild homology of D_{sg}^{dg}(A) for Frobenius algebras.
- Unconditional Cartan criterion: removes the Frobenius hypothesis to prove linear duality with shift [-1] characterizes symmetric Cartan matrices C_A^T = C_A.
- Complete resolution i <-> -1-i duality: explains negative-degree symmetry breaking on asymmetric directed quiver algebras.
