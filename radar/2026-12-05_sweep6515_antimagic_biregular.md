# Sweep #6515 — Antimagic Labellings of (k,2)-Bipartite Graphs (`arXiv:2408.11931`, Cycle #483)

- **Date:** 2026-12-05
- **Paper:** *Antimagic labellings of (k,2)-bipartite biregular graphs*, `arXiv:2408.11931` (`math.CO`)
- **Contribution:** [#6302 — `contributions/2026-12-05_antimagic_biregular/NOTE.md`](../contributions/2026-12-05_antimagic_biregular/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6540` | **Lemma ID:** `LEM-2026-12-05-333315843`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `a3df09d222fdfd77cc2b25067ff40e4e98d1fa071795548110d07ba4729aa96e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Executed the complete layer-by-layer antimagic algorithms across K_{k,2} (k=3..20), 9 connected odd/even (k,2) graphs (including induced C_4 cases), a disconnected k=4 pair, and Eulerian 1-subdivisions of K_5, K_{4,4}, and K_7.
Constructively formalized all cross-layer parity/order bounds (greedy alternating pair sums, root dominance 3m-9 > 2m-1 and 4m-16 > 2m-1, and Theorem 5 disjointness) with zero axioms.
Caught typo 'inverval' at line 1060 and swapped TikZ (r)/(u) IDs in Lemma 1's diagram (lines 436-454).
