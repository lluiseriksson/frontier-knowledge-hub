# Sweep #19794 — Universal Graphs for Spanning Trees (`arXiv:2612.11535`, Cycle #1787)

- **Date:** 2026-12-08
- **Paper:** *Universal Graphs for Spanning Trees*, `arXiv:2612.11535` (`Extremal & Probabilistic Combinatorics (math.CO)`)
- **Contribution:** [#18298 — `contributions/2026-12-08_universal_graphs_spanning_trees/NOTE.md`](../contributions/2026-12-08_universal_graphs_spanning_trees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19824` | **Verifier SHA-256:** `1a3f04043ff863f03614cb6e4c6a0a9d6d17747a3bf0b3c554feb4b3c88bd58a`
- **Verification:** **CLEAN PASS** — `python -W error verify_universal_graphs_spanning_trees.py` -> `CHECKS=260`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UniversalGraphsSpanningTrees.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Constructively verified Lemma lem:separator across paths, binary/ternary trees, and caterpillars (components <= h, <= 2 attachments, at most k-1 two-attachment parts) plus expander ratios
- Formalized 20 Init-only Lean 4.36.0 theorems for separator attachment counts, bipartite expansion 4a / 4s-(s-a), and edge-cut inequalities (ALL_ZERO_BAD)
