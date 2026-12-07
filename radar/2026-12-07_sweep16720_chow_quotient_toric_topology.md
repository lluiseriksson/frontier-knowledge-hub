# Sweep #16720 — Chow Quotient in Toric Topology (`arXiv:2612.07402`, Cycle #1383)

- **Date:** 2026-12-07
- **Paper:** *Chow Quotient in Toric Topology*, `arXiv:2612.07402` (`math.AG/math.AT`)
- **Contribution:** [#15643 — `contributions/2026-12-07_chow_quotient_toric_topology/NOTE.md`](../contributions/2026-12-07_chow_quotient_toric_topology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16750` | **Lemma ID:** `LEM-2026-12-07-333316742`
- **Verification:** **CLEAN PASS** — 20/20 exact Kempf-Ness-Kirwan weight, hypersimplex & Delta(2,4) GIT chamber checks pass (SHA-256 `9c273d6f0ec211c20574d39ea359e2d7a0813186bd4e607f23ea262e155f7daf`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Theorem Kempf-Ness-Kirwan moment-map weight rescaling invariants and exact combinatorial geometry of hypersimplices Delta(2,4), Delta(2,5), Delta(2,6), and Delta(3,6) with binom(n,k) vertices and k/n centroids.
- Exhaustively checked all 8 GIT wall-crossing sign chambers of Delta(2,4) and general-position polystable moment-map barycenters (momentmapcriterion).
- Proved 20 zero-axiom constructive Lean 4.36.0 theorems for hypersimplex dimension gaps, centroid invariants, and chamber counts.
