# Sweep #16228 — Sweeping and Shelling Sequences of Planar Point Sets (`arXiv:2612.07909`, Cycle #1336)

- **Date:** 2026-12-07
- **Paper:** *Sweeping and shelling sequences of point sets*, `arXiv:2612.07909` (`math.CO/cs.CG`)
- **Contribution:** [#15181 — `contributions/2026-12-07_sweeping_shelling_sequences/NOTE.md`](../contributions/2026-12-07_sweeping_shelling_sequences/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16258` | **Lemma ID:** `LEM-2026-12-07-333316695`
- **Verification:** **CLEAN PASS** — 10/10 exhaustive exact permutation geometry suites pass across 4..6-point configurations (SHA-256 `57b875ca98870d7feb652815b9944ad079af2a5b3de0b8e973615da9f1620767`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively verified convex n-gon formulas: shelling = n! (24, 120, 720) and sweeping = n*2^(n-2) (16, 40, 96) >= n^2 - n for n=4,5,6.
- Exhaustively verified Proposition prop_triangular on triangular-hull sets of size 4, 5, 6 (sweeping == shelling identically across every permutation) plus 4-tuple characterizations.
- Exhaustively verified Corollary cor_noncrossing (sweeping <=> shelling + noncrossing path) and strict separation on quad + 1 interior point.
