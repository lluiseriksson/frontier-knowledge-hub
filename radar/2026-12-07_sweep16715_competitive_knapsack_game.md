# Sweep #16715 — Competitive Knapsack Game: No-PNE Cycles, Multi-PNE & Unbounded PoA (`arXiv:2612.07629`, Cycle #1378)

- **Date:** 2026-12-07
- **Paper:** *The Competitive Knapsack Game*, `arXiv:2612.07629` (`cs.GT/cs.CC/cs.DS`)
- **Contribution:** [#15638 — `contributions/2026-12-07_competitive_knapsack_game/NOTE.md`](../contributions/2026-12-07_competitive_knapsack_game/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16745` | **Lemma ID:** `LEM-2026-12-07-333316737`
- **Verification:** **CLEAN PASS** — 12/12 exhaustive 80-pair CKG simulation (0 PNE), multi-PNE & PoA checks pass (SHA-256 `8bdb731c23b202a9c66d54004be11c7b60132f63f13e2ae2aa8c3d8e5ad9bd4c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively simulated all 5 x 16 = 80 list strategy pairs of Proposition prop:noPNE (c=9), proving strictly zero Pure Nash Equilibria and verifying the 4-step deviation cycle.
- Verified Proposition th:twoPNE (c=8) admits multiple distinct PNE payoff profiles including (15, 11) and (15, 9).
- Verified unbounded Price of Anarchy / Price of Stability family (M/2 scaling) plus 20 zero-axiom constructive Lean 4.36.0 theorems.
