# Sweep #10379 — Intertwining Analytic and Topological Gysin Maps on Witt Stratified Spaces (`arXiv:2605.28620`, Cycle #827)

- **Date:** 2026-12-05
- **Paper:** *Smooth atlas stratified spaces, K-Homology Orientations, and Gysin maps. Part 2*, `arXiv:2605.28620` (`Stratified Spaces, Analytic vs Topological K-Homology & Gysin Transfers`)
- **Contribution:** [#9917 — `contributions/2026-12-05_albin_banagl_piazza_k_gysin_part2/NOTE.md`](../contributions/2026-12-05_albin_banagl_piazza_k_gysin_part2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10409` | **Lemma ID:** `LEM-2026-12-05-333316186`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_albin_banagl_piazza_k_gysin_part2.py`, `-W error`, 544 exact Z[1/2]-signature/Adams-Psi2/Gysin-shift checks, sha256 `9ab3f2bba851008746d513f8fa1209c81356aec3e607bc6b674cfea642d0a56e`) + Lean 4.36.0 (`AlbinBanaglPiazzaKGysinPart2.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `9ab3f2bba851008746d513f8fa1209c81356aec3e607bc6b674cfea642d0a56e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Gysin intertwining theorem: proves lambda o f^!_top = f^!_an o lambda for normally nonsingular inclusions of finite CW complexes and compact-Lie fiber bundles.
- Jakob bordism K-homology equivalence: constructs an explicit K*(-)-linear signature isomorphism kappa : K_*^{b/2}(-) -> K_*^an(-)[1/2], giving an independent alternative to Baum-Higson-Schick.
- Sullivan-Siegel to signature orientation match: lifts the Banagl spectrum-level Siegel-Sullivan orientation cleanly into Kasparov K-homology with 2 inverted.
