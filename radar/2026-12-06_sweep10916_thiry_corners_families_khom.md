# Sweep #10916 — Conormal Homology Cycle Obstructions to Full Ellipticity for Codimension-2 Families with Corners (`arXiv:2601.19576`, Cycle #919)

- **Date:** 2026-12-06
- **Paper:** *Geometric obstructions to fully ellipticity for families of manifold with corners*, `arXiv:2601.19576` (`Families of Manifolds with Corners, Groupoid Index Theory & Conormal K-Homology`)
- **Contribution:** [#10367 — `contributions/2026-12-06_thiry_corners_families_khom/NOTE.md`](../contributions/2026-12-06_thiry_corners_families_khom/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10946` | **Lemma ID:** `LEM-2026-12-06-333316278`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_thiry_corners_families_khom.py`, `-W error`, 28 exact conormal chain-complex Euler and embedded d-cube face poset checks, sha256 `ee4c7e3f05c05b4aaa9730d889cc249e53551909141cbdd6771f47d296d9d801`) + Lean 4.36.0 (`ThiryCornersFamiliesKhom.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ee4c7e3f05c05b4aaa9730d889cc249e53551909141cbdd6771f47d296d9d801`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Codim-1 & codim-2 obstruction space (Theorems premierCodThm, secondObstrctSpaceThm): computes the boundary obstruction C*-algebra K-group via conormal homology with K^*(B) coefficients.
- Combinatorial conormal cycle criterion (Theorem secondCodThm): isolates an additional family-base topological obstruction in H_1^{pcn}(X, X_0; K^1(B)) beyond pointwise face indices.
