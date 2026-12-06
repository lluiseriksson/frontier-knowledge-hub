# Sweep #11417 — Structure of LH(LCA) via Extensions and Pre-Compact Subgroups up to Lattice Isogenies (`arXiv:2512.03338`, Cycle #975)

- **Date:** 2026-12-06
- **Paper:** *Structure theorems for the heart of LCA*, `arXiv:2512.03338` (`Condensed/Topological Algebra, Abelian Envelopes & Exact Categories`)
- **Contribution:** [#10755 — `contributions/2026-12-06_braunling_ren_structure_heart_lca/NOTE.md`](../contributions/2026-12-06_braunling_ren_structure_heart_lca/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11447` | **Lemma ID:** `LEM-2026-12-06-333316334`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_braunling_ren_structure_heart_lca.py`, `-W error`, 97 exact lattice-isogeny Ore square, index multiplicativity & dense Z[sqrt(d)] rank checks, sha256 `4424221c814b11376488e6fbb406031126c143ea4e81eacfa0f35525c85d3c5f`) + Lean 4.36.0 (`BraunlingRenStructureHeartLca.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4424221c814b11376488e6fbb406031126c143ea4e81eacfa0f35525c85d3c5f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Unique Ghost-LCA Extension (Main Correspondence): splits every object in the abelian envelope LH(LCA) into an LCA quotient and a quasi-abelian ghost kernel.
- Hausdorff Geometric Model for Ghost Objects (Main Theorem): realizes formal non-LCA cokernels concretely via Ghost ~ PGA[S_Lattice^{-1}] using lattice isogenies.
