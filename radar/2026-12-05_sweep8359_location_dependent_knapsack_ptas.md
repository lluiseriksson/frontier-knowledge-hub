# Sweep #8359 — Location-Dependent Knapsack FPTAS & PTAS (`arXiv:2611.35220`, Cycle #579)

- **Date:** 2026-12-05
- **Paper:** *The Location-Dependent Knapsack Problem*, `arXiv:2611.35220` (`Combinatorial Optimization / Approximation Schemes / Scheduling & Knapsack`)
- **Contribution:** [#8075 — `contributions/2026-12-05_location_dependent_knapsack_ptas/NOTE.md`](../contributions/2026-12-05_location_dependent_knapsack_ptas/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8389` | **Lemma ID:** `LEM-2026-12-05-333315938`
- **Verification:** **CLEAN PASS** — verify_location_dependent_knapsack_ptas.py + LocationDependentKnapsackPtas.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `d4aa0c988d2b5ae246eb24afa1025679f9e1d3956bdbce60b5dbe4d90a88c394`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Confirmed Table 1 counterexample (L=10, s=v=[5,4,3,3,3,2]) exhaustively: KP-optimal packings give 69 and 67 while {5,4} of weight 9 yields optimal LKP_L profit 70.
Verified Lemma 1 Smith-type adjacent swap difference si*vj - sj*vi across all 120 permutations plus exact ECP reduction closed form (M=8A^2) and 1||sum w_j T_j tardiness identity.
Passed 240 pure-stdlib exact checks and 20 zero-axiom Lean 4.36.0 theorems on OVH Limburgo (-DwarningAsError=true, 0 Quot.sound).
