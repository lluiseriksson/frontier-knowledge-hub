# Sweep #6079 — Sparse Polynomial Systems With 38 Positive Roots From Bipartite Complexes (`arXiv:1510.05622`, Cycle #449)

- **Date:** 2026-12-05
- **Paper:** *Sparse Polynomial Systems with many Positive Solutions from Bipartite Simplicial Complexes*, `arXiv:1510.05622` (`math.AG`)
- **Contribution:** [#5903 — `contributions/2026-12-05_bipartite_fewnomial_complexes/NOTE.md`](../contributions/2026-12-05_bipartite_fewnomial_complexes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6104` | **Lemma ID:** `LEM-2026-12-05-333315809`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `fddeed98a0eaffbaf21b3aeba33c2bdce44ade6f45d4bdee585ed87a4878e9a8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked all 462 6-subsets of C(11,5) with nu(k)=k^6 and all maximal 5x5 minors of Appendix A's exact 5x11 matrix C in pure Q, certifying all 56 regular simplices and 38 positively decorated simplices (c_5 = 38 > 2^5).
Verified ex:simcomp6 (all 6 triangles regular, 2-colorable, positively decorated) and ex:C63 (5/6 regular tetrahedra positively decorated by exact 3x6 integer matrix).
Expanded G(X,Y) and Delannoy diagonal D(Z) in exact Q[[Z]] matching all 11 Table table:compar entries through d=21 (26572086) plus 20 zero-axiom Lean 4.36.0 theorems.
