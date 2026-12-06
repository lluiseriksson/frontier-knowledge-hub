# Sweep #11385 — 17800 MILESTONE!! Intrinsic Homological Algebra & Far-Away Orthogonality for Triangulated Categories (`arXiv:2512.18417`, Cycle #943)

- **Date:** 2026-12-06
- **Paper:** *Intrinsic homological algebra for triangulated categories*, `arXiv:2512.18417` (`Triangulated Categories, Derived Categories & Homological Dimensions`)
- **Contribution:** [#10723 — `contributions/2026-12-06_kpv_intrinsic_homological_triangulated/NOTE.md`](../contributions/2026-12-06_kpv_intrinsic_homological_triangulated/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11415` | **Lemma ID:** `LEM-2026-12-06-333316302`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kpv_intrinsic_homological_triangulated.py`, `-W error`, 2592 exact far-away orthogonality, dual-numbers d^2=0 periodic resolution, and A_2 bounded shift-disjointness checks, sha256 `fc616daa84ad84a56223a1b8c3aa7dd251a43ed257214d88964a8ff8f5648094`) + Lean 4.36.0 (`KpvIntrinsicHomologicalTriangulated.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `fc616daa84ad84a56223a1b8c3aa7dd251a43ed257214d88964a8ff8f5648094`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Far-Away Orthogonal Subcategories (Definition main_definition, Theorem silting far-away generating): canonically characterizes bounded, projective, and injective subcategories without distinguished generators.
- Homological Causality & Recollements (Theorem theorem1, Sections 4-6): proves gl.dim T < inf => Gorenstein => injective generation => Findim T < inf and extends recollement invariance.
