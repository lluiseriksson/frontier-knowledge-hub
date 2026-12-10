# The Arithmetic of Sandpile Avalanches on the Square Lattice (`arXiv:2612.09288`)

- **Cycle:** `#3018` | **Contrib:** `#24533` | **Sweep:** `#27254`
- **Opportunity ID:** `OPP-2026-12-10-27159`
- **Domain:** `Combinatorics & Cellular Automata (math.CO; nlin.CG)`
- **Python Verifier (`-W error`):** [`verify_sandpile_avalanche.py`](./verify_sandpile_avalanche.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8a78cbda60465bb6f979ff26f7669606d0aabd52a41592303f9f0807d234462e`
- **Lean 4.36.0 Module:** [`SandpileAvalancheArith.lean`](./SandpileAvalancheArith.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Abelian sandpile Least Action Principle lem:least H + Delta F <= 3 => u_H <= F, wave/phase decomposition convergence eq:phases, and source exponential upper bound max u <= a*4^d - 1 eq:source on 7x7 square lattice.

- Verified 3 exact integer lattice suites matching stabilized 7x7 sandpile odometer u_H against parallel phase waves and superharmonic obstacles F
- Formalized 20 Init-only Lean 4.36.0 theorems including toppling_conserves_mass, laplacian_self_topple_eq, and relative_fort_degree_bound (ALL_ZERO_BAD)
