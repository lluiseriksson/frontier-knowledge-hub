# Sweep #11960 — Mackey Embedding for Reduced C*-Algebras of Real Reductive Groups (`arXiv:2508.02504`, Cycle #1073)

- **Date:** 2026-12-06
- **Paper:** *A Mackey embedding for reduced C*-algebras of real reductive groups*, `arXiv:2508.02504` (`Representation Theory, Real Reductive Lie Groups & Operator K-Theory`)
- **Contribution:** [#11229 — `contributions/2026-12-06_clare_higson_roman_mackey_embedding/NOTE.md`](../contributions/2026-12-06_clare_higson_roman_mackey_embedding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11990` | **Lemma ID:** `LEM-2026-12-06-333316432`
- **Verification:** **CLEAN PASS** — 69 zero-float exact-Q/Z checks pass (SHA-256 `7dd811ccc3279a4168485016722c620209439a56820c896f239030b3d3fe1233`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Isometric Mackey Embedding via R-Groups (Sec. 5-6): lifts tempered-dual parameter rescaling to C*_r(G) automorphisms despite nontrivial Knapp-Stein R-group intertwiners.
- Mapping Cone & Connes-Kasparov Identification (Thm. 6): identifies the continuous deformation field {C*_r(G_t)} as Cone(alpha) and proves alpha_* = CK.
