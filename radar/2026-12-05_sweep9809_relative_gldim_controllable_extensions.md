# Sweep #9809 — Relative Global Dimension of Controllable & Tensor Extensions (`arXiv:2609.31642`, Cycle #702)

- **Date:** 2026-12-05
- **Paper:** *Relative Global Dimension of Controllable Extensions*, `arXiv:2609.31642` (`Homological Algebra & Representation Theory / Artin Algebras`)
- **Contribution:** [#9425 — `contributions/2026-12-05_relative_gldim_controllable_extensions/NOTE.md`](../contributions/2026-12-05_relative_gldim_controllable_extensions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9839` | **Lemma ID:** `LEM-2026-12-05-333316061`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_relative_gldim_controllable_extensions.py`, `-W error`, 116 exact quiver-embedding/ideal-radical/additivity checks, sha256 `4f389a702887b052b9779cd38abe773414ff5949a7dc1e2d9fea788c9b9c969b`) + Lean 4.36.0 (`RelativeGldimControllableExtensions.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4f389a702887b052b9779cd38abe773414ff5949a7dc1e2d9fea788c9b9c969b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Controllability & bilateral radical theorem (`Thm teo:BilateralIdealIsControllable`): proves `gldim(A / A J(B) A) <= gldim(A, B)` in general and equality whenever `J(B)` is two-sided in `A`, realizing every finite-dimensional algebra `C` with `gldim(A, B) = gldim(C)`.
Relative Kunneth & tensor additivity (`Thms teo:ComputesGlobalDimensionOfTensorProductOfExtensions, teo:RelativeKunnethFormula`): establishes `gldim(A x C, B x D) = gldim(A, B) + gldim(C, D)` for homologically controllable extensions.
Quiver counterexamples & matrix verification: `verify_relative_gldim_controllable_extensions.py` verifies `116` exact checks including symbolic `3 x 3` upper-block multiplication for the gap `N = 1..11` zigzag quiver family.
