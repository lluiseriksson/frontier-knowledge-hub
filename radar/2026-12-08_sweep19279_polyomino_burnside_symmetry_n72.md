# Sweep #19279 — Exact 40-Digit Burnside Polyomino Symmetry & Growth Consistency Up to n = 72 (`arXiv:2612.10477`, Cycle #1717)

- **Date:** 2026-12-08
- **Paper:** *Counting polyominoes up to n=72*, `arXiv:2612.10477` (`Enumerative Combinatorics & Lattice Statistical Mechanics (math.CO)`)
- **Contribution:** [#17888 — `contributions/2026-12-08_polyomino_burnside_symmetry_n72/NOTE.md`](../contributions/2026-12-08_polyomino_burnside_symmetry_n72/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19309` | **Lemma ID:** `LEM-2026-12-08-333317076`
- **Verification:** **CLEAN PASS** — python -W error verify_polyomino_burnside_symmetry_n72.py -> CHECKS=41/41, OVERALL: ALL PASS; lean -DwarningAsError=true PolyominoBurnsideSymmetryN72.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `b2e5def12b476b1c9dd6caf1c17edb955927040f95ae9e6d15f78bd9f76b8e94`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Independent exact lattice enumeration of all fixed, one-sided, and free polyominoes for n=1..5 (Fixed=1,2,6,19,63; Free=1,1,2,5,12) matching Burnside D_4/C_4 orbits
Exact 40-digit cross-consistency verification at n=71 and n=72: 4*Free(71) - 2*OneSided(71) = M90(71) + M45(71) = 248058704926494406000 with R90(71) = 0 (since 71 == 3 mod 4), and implied Fixed(36) from M90V(72)
Formalized Burnside mirror extraction 2*M = 8*Free - 4*OneSided, Klarner bounds Fixed <= 8*Free <= 8*Fixed, and D_4 symmetry parity across 20 Lean 4.36.0 theorems
