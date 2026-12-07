# Sweep #16245 — Backbite Reconfiguration Diameter in Ore Graphs (`arXiv:2612.06842`, Cycle #1353)

- **Date:** 2026-12-07
- **Paper:** *Backbite reconfiguration of Hamiltonian paths under Ore's condition*, `arXiv:2612.06842` (`math.CO`)
- **Contribution:** [#15198 — `contributions/2026-12-07_ore_hamiltonian_backbite_reconfig/NOTE.md`](../contributions/2026-12-07_ore_hamiltonian_backbite_reconfig/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16275` | **Lemma ID:** `LEM-2026-12-07-333316712`
- **Verification:** **CLEAN PASS** — 18/18 exhaustive backbite reconfiguration BFS, lem:closing, & lem:rotate checks pass (SHA-256 `3376e1335ff589d4d3ae821ecb6be0c698df895afeed363fba5cafc805700f66`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Constructed full Hamiltonian-path backbite reconfiguration graphs R(G) for C_4, C_5+chords, K_{3,3}, K_{2,2,2}, asymmetric Ore n=6, and sparse Ore n=7, proving connectivity with diam << 174n+6.
- Exhaustively verified Lemma lem:closing on every non-adjacent endpoint Hamiltonian path across all 6 Ore graphs (closing backbite exists at both endpoints).
- Verified Lemma lem:rotate rotation distance dist_{R(G)}(AB, BA) <= 2 across Hamiltonian cycle splits.
