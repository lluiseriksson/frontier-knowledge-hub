# Sweep #9835 — K_2-Regularity Equals Smoothness for Affine Toric Varieties (`arXiv:2608.27761`, Cycle #728)

- **Date:** 2026-12-05
- **Paper:** *K_2-regularity is Equivalent to Smoothness for Toric Varieties*, `arXiv:2608.27761` (`Algebraic K-Theory & Toric Geometry`)
- **Contribution:** [#9451 — `contributions/2026-12-05_toric_k2_regularity_smooth/NOTE.md`](../contributions/2026-12-05_toric_k2_regularity_smooth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9865` | **Lemma ID:** `LEM-2026-12-05-333316087`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_toric_k2_regularity_smooth.py`, `-W error`, 17 exact toric-cone/NK-filtration checks, sha256 `48e8e272d5347765732d87364f834604e07a07ccc2fa6dffbbe30f2ea2180fd9`) + Lean 4.36.0 (`ToricK2RegularitySmooth.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `48e8e272d5347765732d87364f834604e07a07ccc2fa6dffbbe30f2ea2180fd9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Simplicial criterion (`Theorem thm:K1-intro`): over char 0 fields, simplicial affine toric varieties are smooth iff K_1-regular.
- Non-simplicial obstruction (`Theorem thm:K2-intro` & `Lemma lemma: base case`): every non-simplicial affine toric variety fails K_2-regularity by reduction to the 3-dimensional non-simplicial quadric-cone base case.
- Sheaf comparison: pairs NK_1, NK_2 Hochschild-to-cdh formulas with Danilov M-graded logarithmic sheaves tilde{Omega}^q_X(m).
