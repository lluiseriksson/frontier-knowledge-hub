# Sweep #16250 — Univariate Tropical Classification Fan Facet-Graph Diameters (`arXiv:2612.06868`, Cycle #1358)

- **Date:** 2026-12-07
- **Paper:** *Connectivity and graph diameters of univariate tropical classification fans*, `arXiv:2612.06868` (`math.CO/math.AG`)
- **Contribution:** [#15203 — `contributions/2026-12-07_tropical_classification_fan_diameters/NOTE.md`](../contributions/2026-12-07_tropical_classification_fan_diameters/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16280` | **Lemma ID:** `LEM-2026-12-07-333316717`
- **Verification:** **CLEAN PASS** — 40/40 exact activation-word & H_L(q) facet-graph diameter checks pass (SHA-256 `e9be8afe2c1f4dd09347f017f60d5bfaaaed03255ae36b1fed01a60bb4bc1ea4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified contiguous-block activation-word realizability (lem:words) and facet-adjacency run-word graphs H_L(q) for (r,q) in {(2,3),(3,4)}.
- Verified exact star-transposition expansions of size (r+1)!, double-path diameters, Cartesian product additivity eq:product (thm:facets), and thm:feasibility.
- Proved 20 zero-import constructive Lean 4.36.0 theorems on factorial monotonicity factNat m <= factNat (m+1) and exact fan diameter additivity.
