# Sweep #16698 — Nowhere-Zero 8-Flows on All Flow-Admissible Signed Graphs (`arXiv:2612.06685`, Cycle #1361)

- **Date:** 2026-12-07
- **Paper:** *Every flow-admissible signed graph has a nowhere-zero 8-flow*, `arXiv:2612.06685` (`math.CO`)
- **Contribution:** [#15621 — `contributions/2026-12-07_signed_graph_nowhere_zero_8_flow/NOTE.md`](../contributions/2026-12-07_signed_graph_nowhere_zero_8_flow/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16728` | **Lemma ID:** `LEM-2026-12-07-333316720`
- **Verification:** **CLEAN PASS** — 74/74 exact cut-piece 8-flow, Z_2 x Z_3 balanced & Tutte d-factor checks pass (SHA-256 `1a72607e36c3a3b030f48150f91ce66abd6c777c0c211fc0adee0eda4bf1b9af`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Cut-Piece Extension Lemma (lem:piece-extension) 1-edge negative-loop solutions (-s/2) and exhaustive heavy/light 2-edge cut-piece 8-flow lifts across s in {+-6} and t in {+-2,+-4}.
- Verified explicit nowhere-zero 8-flow and balanced Z_2 x Z_3-flow witnesses on all-negative K_4 and unbalanced cubic dumbbells.
- Exhaustively checked Tutte's d-factor condition (thm:tutte) across all 3^n vertex partitions on K_4 and prism factor graphs, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
