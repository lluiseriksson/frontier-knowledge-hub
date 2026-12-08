# Sweep #18729 — Overlap Non-Cover Theorem D(u), 2D Picture Coverability Poset & Pi^0_3 Complexity (`arXiv:2612.09734`, Cycle #1612)

- **Date:** 2026-12-08
- **Paper:** *On computability-theoretic aspects of infinite pictures*, `arXiv:2612.09734` (`Computability Theory, Formal Languages & Symbolic Lattices (math.LO, cs.LO)`)
- **Contribution:** [#17462 — `contributions/2026-12-08_infinite_picture_cover_computability/NOTE.md`](../contributions/2026-12-08_infinite_picture_cover_computability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18759` | **Lemma ID:** `LEM-2026-12-08-333316971`
- **Verification:** **CLEAN PASS** — python -W error verify_infinite_picture_cover_computability.py -> CHECKS=119/119, OVERALL: ALL PASS; lean -DwarningAsError=true InfinitePictureCoverComputability.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c5172fe79b6bc0c4472ff03c1c9dcd90e29122cddf15bf44e5b5bf3e5d4470c0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive combinatorial proof of Remark rem:non-cover across all admissible binary words of length 3..7 confirming u covers D(u)=u*u^{[-]} while D(u) never appears in u^omega
Exact primitive-recursive stage simulation separating FIN-stabilizing periodic covers (Sigma^0_2) from unbounded zero-runs blocking finite quasiperiods (Pi^0_3)
Exact 2D (m x n)-picture coverability cell checker & non-modular pentagon lattice N_5 Dedekind violation witness for finite ideals in C^2_Sigma
