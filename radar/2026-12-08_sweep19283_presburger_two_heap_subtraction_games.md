# Sweep #19283 — Semilinear Losing Positions & Resolution of Larsson-Saha-Yokoo Figure 17 (`arXiv:2612.10523`, Cycle #1721)

- **Date:** 2026-12-08
- **Paper:** *Presburger Definability of Losing Positions in a Family of Two-Dimensional Subtraction Games*, `arXiv:2612.10523` (`Combinatorial Game Theory & Logic in Computer Science (cs.LO, math.CO, cs.DM)`)
- **Contribution:** [#17892 — `contributions/2026-12-08_presburger_two_heap_subtraction_games/NOTE.md`](../contributions/2026-12-08_presburger_two_heap_subtraction_games/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19313` | **Lemma ID:** `LEM-2026-12-08-333317080`
- **Verification:** **CLEAN PASS** — python -W error verify_presburger_two_heap_subtraction_games.py -> CHECKS=36/36, OVERALL: ALL PASS; lean -DwarningAsError=true PresburgerTwoHeapSubtractionGames.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `2785979ecffe4bfbddef8b6686befe7ec0312a8f8866fe26678fb21d4800a92c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Sprague-Grundy / P-position verification of Lemma 2.2 parity halving (x, 2k+eps) in P(S_n) <=> (x, k) in P(T_n) and Lemma 2.3 diagonal periods t_n = 2n+2 (odd n) or 2n+3 (even n)
Verified Main Theorem 3 on Figure 17 (n=2, S_2 = {(1,2),(3,4),(4,6)}): BFS closure of all 5 coloring rules from Purple (0,0), (0,1) lies 100% inside P_2 and matches Lemma 2.1 partition N^2 \ A = A + S
Formalized exact even/odd period formulas periodTn(2k)=4k+3 and periodTn(2k+1)=4k+4, parity invariance under even moves, and Figure 17 slope bounds across 20 Lean 4.36.0 theorems
