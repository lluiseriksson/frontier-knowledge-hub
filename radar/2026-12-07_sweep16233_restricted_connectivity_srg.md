# Sweep #16233 — Restricted Connectivity kappa_2 of Strongly Regular Graphs (`arXiv:2612.07164`, Cycle #1341)

- **Date:** 2026-12-07
- **Paper:** *The restricted connectivity of strongly regular graphs*, `arXiv:2612.07164` (`math.CO`)
- **Contribution:** [#15186 — `contributions/2026-12-07_restricted_connectivity_srg/NOTE.md`](../contributions/2026-12-07_restricted_connectivity_srg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16263` | **Lemma ID:** `LEM-2026-12-07-333316700`
- **Verification:** **CLEAN PASS** — 5866/5866 exact SRG restricted connectivity, CKK separator, and moment checks pass (SHA-256 `a306fb47e769a6515263f36c6ac354bc2a5bb56ca5553d91566b59f592fa8a3d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively computed exact restricted connectivity kappa_2(G) on Petersen (4=xi), Rook L_2(3) (4=xi-1), Paley P(13) (8=xi), Triangular T(6) (9=xi-1), and Clebsch (8=xi) graphs.
- Verified Theorem thm:both half (kappa_2=xi when max{lambda,mu} < k/2) and Theorem thm:uniform (kappa_2 >= xi-1 when lambda < k/2).
- Exhaustively verified Lemma lem:mom union-neighborhood inequality i(i+1)|X| >= 2ijk - j(j-1)mu + 2e(mu-lambda) across 1, 2, 3-vertex subsets and CKK separator bounds.
