# Sweep #19280 — Joint Undecidability of 1D Cellular Automata Time-Symmetry Variants (`arXiv:2612.11063`, Cycle #1718)

- **Date:** 2026-12-08
- **Paper:** *Time-symmetry is undecidable for one-dimensional cellular automata*, `arXiv:2612.11063` (`Symbolic Dynamics, Computability & Cellular Automata (cs.FL, cs.CC, math.DS)`)
- **Contribution:** [#17889 — `contributions/2026-12-08_cellular_automata_time_symmetry_undecidable/NOTE.md`](../contributions/2026-12-08_cellular_automata_time_symmetry_undecidable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19310` | **Lemma ID:** `LEM-2026-12-08-333317077`
- **Verification:** **CLEAN PASS** — python -W error verify_cellular_automata_time_symmetry_undecidable.py -> CHECKS=112/112, OVERALL: ALL PASS; lean -DwarningAsError=true CellularAutomataTimeSymmetryUndecidable.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `ff6e0228f93a2ecd8e8e06e8c37a9204f4994b2580ca63476d721e4f2a49aa51`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive verification on S_4 and S_5 of strong-real equivalence (Def 1): p^{-1} = h p h (h^2 = id) iff p is a product of two involutions g o h, contrasted with Z_3 cyclic obstruction
Exact verification on finite periodic rings Z_N of spatial-reflection shift conjugation sigma^{-1} = R sigma R, F x F^{-1} coordinate-swap time-symmetry, and Z_P modular counter reversal
Formalized spatial reflection involution reflIdx_involution, TS/ATS/WTS/WATS inclusion chain, De Morgan inseparability, and CA window arithmetic across 20 Lean 4.36.0 theorems
