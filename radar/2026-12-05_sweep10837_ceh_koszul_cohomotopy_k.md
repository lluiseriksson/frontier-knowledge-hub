# Sweep #10837 — Cohomotopy K-Groups K_Kos^n(A) = K_n(thick_A(k)) ~= K_n(A^!) & Chern Character to HC^n(A) (`arXiv:2605.05128`, Cycle #840)

- **Date:** 2026-12-05
- **Paper:** *Algebraic K-theory, cohomotopy K-groups, and Koszul duality*, `arXiv:2605.05128` (`Koszul Duality, Contravariant K-Theory & Cyclic Cohomology Chern Characters`)
- **Contribution:** [#10288 — `contributions/2026-12-05_ceh_koszul_cohomotopy_k/NOTE.md`](../contributions/2026-12-05_ceh_koszul_cohomotopy_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10867` | **Lemma ID:** `LEM-2026-12-05-333316199`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ceh_koszul_cohomotopy_k.py`, `-W error`, 88 exact Koszul-Hilbert-series/quadratic-perp checks, sha256 `83edfb3ceb23d022d4f5c2b25275e82e6d15fc2f67e5b1d72009ecd0d3c0a570`) + Lean 4.36.0 (`CehKoszulCohomotopyK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `83edfb3ceb23d022d4f5c2b25275e82e6d15fc2f67e5b1d72009ecd0d3c0a570`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Contravariant K-theory model (Theorem thm:intro-main(a)): realizes Loday's cohomotopical K-groups via K_n(thick_A(k)) ~= K_n(A^!).
- Cyclic cohomology Chern character (Theorem thm:intro-main(b)): lifts ch_n(A^!) across Jones-McCleary HC_n^-(A^!) ~= HC^n(A).
- Broad applicability: covers classical linear/quadratic Koszul algebras TV/(R) and A_infinity-algebras.
