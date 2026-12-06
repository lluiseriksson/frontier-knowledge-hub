# Sweep #12409 — Higher Orbital Integrals on Cartan Motion Groups and Mackey Deformation (`arXiv:2507.21008`, Cycle #1077)

- **Date:** 2026-12-06
- **Paper:** *Higher orbital integrals on motion groups and Mackey deformation*, `arXiv:2507.21008` (`Noncommutative Geometry, Cyclic Cohomology & Real Reductive Groups`)
- **Contribution:** [#11613 — `contributions/2026-12-06_roman_song_tang_higher_orbital_integrals/NOTE.md`](../contributions/2026-12-06_roman_song_tang_higher_orbital_integrals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12439` | **Lemma ID:** `LEM-2026-12-06-333316436`
- **Verification:** **CLEAN PASS** — 16 zero-float exact-Q/Z checks pass (SHA-256 `083c0e10c4a82afecd24f6b88c67c6ff421fcc72b59bfb75d3759b38b9654a26`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicit Motion Group Cyclic Cocycles (Def. 3 / Sec. 3): constructs degree-n Hochschild/cyclic cocycles tau_{A,x} via antisymmetrized A-projections.
- Mackey Deformation Limit Formula (Thm. 1): generalizes Song-Tang degree-0 trace convergence to arbitrary unequal-rank higher orbital integrals with explicit Jacobian J_phi = 2^{-dim(N)/2}.
