# Sweep #17658 — Undecidability of Tiling by Convex Prototiles (`arXiv:2612.06357`, Cycle #1431)

- **Date:** 2026-12-07
- **Paper:** *Undecidability of Tiling by Convex Prototiles*, `arXiv:2612.06357` (`cs.DM / cs.CG / math.CO`)
- **Contribution:** [#16511 — `contributions/2026-12-07_convex_prototile_domino_undecidable/NOTE.md`](../contributions/2026-12-07_convex_prototile_domino_undecidable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17688` | **Lemma ID:** `LEM-2026-12-07-333316790`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact rational angle/length & 2x2 Wang-cluster verifier (SHA-256 `9909667fe590f26e05a0440db06f6dee13a4a9b1191339161381164391ef465d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Reduced arbitrary Wang tilesets W_n to 6|W_n| convex (5+)-gons C(W_n) simulating Wang matching rules edge-to-edge.
Enforced inner angles > 60 deg (forbidding 3-tile 180-deg sums), non-supplementary angle pairs (alpha_i + alpha_j != 180), and distinct non-shared edge lengths.
Excluded all self-tiling pentagon/hexagon families and established undecidability of the plane Domino problem for convex protosets.
