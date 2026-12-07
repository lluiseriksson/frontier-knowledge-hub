# Sweep #16729 — Point Set Mappings under Grouped Translation (`arXiv:2612.07440`, Cycle #1392)

- **Date:** 2026-12-07
- **Paper:** *Point Set Mappings under Grouped Translation*, `arXiv:2612.07440` (`cs.CG`)
- **Contribution:** [#15652 — `contributions/2026-12-07_point_set_mappings_grouped_translation/NOTE.md`](../contributions/2026-12-07_point_set_mappings_grouped_translation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16759` | **Lemma ID:** `LEM-2026-12-07-333316751`
- **Verification:** **CLEAN PASS** — 13/13 exact 1D MLFT, laminar Fitch DP & disjoint triangle-violation checks pass (SHA-256 `b08c1f4621d1f948c580beb27804c0fdfb4e5386fd9ce15809fe82743c867528`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified 1D free grouped-translation minimum length MLFT_1 exact nested-group reconstruction and sorted displacement telescoping.
- Verified laminar hierarchical group-count small-parsimony dynamic programming (thm:matchedgiventreecount) against exhaustive edge-shift search.
- Verified explicit 4-point counterexamples proving Disjoint group cardinality (2+1 < 4) and length (3+3 < 12) violate the triangle inequality (tab:overview_matched), plus 20 zero-axiom constructive Lean 4.36.0 theorems.
