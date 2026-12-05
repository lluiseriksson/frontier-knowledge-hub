# Sweep #10317 — Balanced Pairs of Cartan-Eilenberg Complexes & C-E Tate Balance Over Virtually Gorenstein Rings (`arXiv:2608.09979`, Cycle #765)

- **Date:** 2026-12-05
- **Paper:** *Balanced pairs of Cartan-Eilenberg complexes over virtually Gorenstein rings*, `arXiv:2608.09979` (`Homological Algebra, Chain Complexes & Gorenstein Tate Cohomology`)
- **Contribution:** [#9855 — `contributions/2026-12-05_cartan_eilenberg_balanced_tate/NOTE.md`](../contributions/2026-12-05_cartan_eilenberg_balanced_tate/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10347` | **Lemma ID:** `LEM-2026-12-05-333316124`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_cartan_eilenberg_balanced_tate.py`, `-W error`, 280 exact F_2-complex/C-E-exactness/Frobenius-Tate-balance checks, sha256 `93f248c0e22c1804f07edfc9db8d300e0f101b7b8169e51d50677d079c375594`) + Lean 4.36.0 (`CartanEilenbergBalancedTate.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `93f248c0e22c1804f07edfc9db8d300e0f101b7b8169e51d50677d079c375594`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Efficiency (`prop-1`): proves (Ch(R), C-E) satisfies Stovicek's efficiency axioms for Eklof-Trlifaj approximation and cotorsion completeness.
- Balanced characterization (`thm-1, thm-2`): proves (C-E(GProj), C-E(GInj)) balancedness characterizes left virtually Gorenstein rings (under completeness).
- C-E Tate balance & AM sequences (`thm-3, thm-4, thm-5`): proves projective/injective Tate cohomology and Tor balance matching Gillespie models.
