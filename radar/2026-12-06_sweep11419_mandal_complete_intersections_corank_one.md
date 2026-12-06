# Sweep #11419 — Complete Intersections and Projective Splitting in Corank One over Affine Algebras (`arXiv:2512.02373`, Cycle #977)

- **Date:** 2026-12-06
- **Paper:** *Methods in complete intersections in corank one*, `arXiv:2512.02373` (`Commutative Algebra, Projective Modules & Algebraic K-Theory`)
- **Contribution:** [#10757 — `contributions/2026-12-06_mandal_complete_intersections_corank_one/NOTE.md`](../contributions/2026-12-06_mandal_complete_intersections_corank_one/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11449` | **Lemma ID:** `LEM-2026-12-06-333316336`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mandal_complete_intersections_corank_one.py`, `-W error`, 134 checks) + Lean 4.36.0 (`MandalCompleteIntersectionsCorankOne.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `25fdbe2407f87bce5cd4975aec24b52f5cac6523cef1d1f39516b11f4122b53d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Quotient Cancellation Reduction (Hypothesis 1): adapts Murthy's corank-zero framework to rank d-1 projective modules via stably-free rank-(d-2) cancellation on quotients A/I.
- Unconditional Characteristic-p Corollaries (Sections 1 & 4): validates moving, splitting, and 2-out-of-3 complete-intersection theorems unconditionally for affine algebras over F_p-bar.
