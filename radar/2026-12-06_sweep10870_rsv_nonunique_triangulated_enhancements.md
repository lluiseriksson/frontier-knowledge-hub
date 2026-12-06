# Sweep #10870 — Non-Unique Triangulated Enhancements via N >= 8q+7 (Undirected) and N >= l+3 (Directed) Formality (`arXiv:2603.25117`, Cycle #873)

- **Date:** 2026-12-06
- **Paper:** *New examples of non-unique enhancements for triangulated categories*, `arXiv:2603.25117` (`Triangulated Categories, A_infty-Enhancements & N-Formality Thresholds`)
- **Contribution:** [#10321 — `contributions/2026-12-06_rsv_nonunique_triangulated_enhancements/NOTE.md`](../contributions/2026-12-06_rsv_nonunique_triangulated_enhancements/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10900` | **Lemma ID:** `LEM-2026-12-06-333316232`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_rsv_nonunique_triangulated_enhancements.py`, `-W error`, 193 exact Stasheff cocycle/Hochschild degree/directed-quiver bound checks, sha256 `d1276371fe9d6ab510148dc4c3002544ac8e5b3fd440c0f26098f745cc0b2a5c`) + Lean 4.36.0 (`RsvNonuniqueTriangulatedEnhancements.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d1276371fe9d6ab510148dc4c3002544ac8e5b3fd440c0f26098f745cc0b2a5c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Undirected N-formality reconstruction (Theorem thm - undirected): proves D_fp(A) ~= D_fp(H*(A)) when A is N-formal for N >= 8q + 7.
- Sharp directed bound (Theorem thm - directed): drops the required formality threshold to N >= l + 3 for finite directed quiver lengths l.
- Bounded t-structure examples: exhibits non-unique enhancements carrying non-degenerate bounded t-structures.
