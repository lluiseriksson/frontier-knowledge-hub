# Sweep #14814 — GLMY Path Homology & Short Moves (`arXiv:2407.17001`, Cycle #1257)

- **Date:** 2026-12-07
- **Paper:** *Path homology of digraphs without multisquares and its comparison with homology of spaces*, `arXiv:2407.17001` (`math.AT`)
- **Contribution:** [#13851 — `contributions/2026-12-07_fu_ivanov_glmy_path_homology/NOTE.md`](../contributions/2026-12-07_fu_ivanov_glmy_path_homology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14844` | **Lemma ID:** `LEM-2026-12-07-333316616`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`14/14` checks, G_main Omega dims [11,24,21,7,0,0] vs [11,24,21,7,1,0], SHA-256 `37c14e65...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `37c14e65`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Confirmed exact GLMY Omega_n dimensions match thick (F_2) and thick-bipartite (Q) S_n-class counts across grid, 3-cube, G', and G_main.
Established G_main Omega_*(G; Q) = [11, 24, 21, 7, 0, 0] vs Omega_*(G; F_2) = [11, 24, 21, 7, 1, 0], yielding chi^Q(G) - chi^{F_2}(G) = -1 from the single 12-vertex non-bipartite S_4-class with a 9-cycle.
Formalized complete 9-cycle non-2-colorability and odd-cycle 2*x=0 torsion proof in Lean 4.36.0 with 20 zero-axiom theorems.
