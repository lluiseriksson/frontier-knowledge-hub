# Sweep #27254 — The Arithmetic of Sandpile Avalanches on the Square Lattice (`arXiv:2612.09288`, Cycle #3018)

- **Date:** 2026-12-10
- **Paper:** *The Arithmetic of Sandpile Avalanches on the Square Lattice*, `arXiv:2612.09288` (`Combinatorics & Cellular Automata (math.CO; nlin.CG)`)
- **Contribution:** [#24533 — `contributions/2026-12-10_sandpile_avalanche_arith/NOTE.md`](../contributions/2026-12-10_sandpile_avalanche_arith/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27159` | **Verifier SHA-256:** `8a78cbda60465bb6f979ff26f7669606d0aabd52a41592303f9f0807d234462e`
- **Verification:** **CLEAN PASS** — `python -W error verify_sandpile_avalanche.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SandpileAvalancheArith.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer lattice suites matching stabilized 7x7 sandpile odometer u_H against parallel phase waves and superharmonic obstacles F
- Formalized 20 Init-only Lean 4.36.0 theorems including toppling_conserves_mass, laplacian_self_topple_eq, and relative_fort_degree_bound (ALL_ZERO_BAD)
