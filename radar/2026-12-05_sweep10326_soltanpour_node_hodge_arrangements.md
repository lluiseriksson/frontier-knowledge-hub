# Sweep #10326 — Node Invariant psi, Deletion-Restriction & Mixed Hodge Weights for Curve Arrangements (`arXiv:2607.24437`, Cycle #774)

- **Date:** 2026-12-05
- **Paper:** *From Regions to Hodge Structures: The Topological Study of semialgebraic Curves Configurations*, `arXiv:2607.24437` (`Combinatorial Algebraic Geometry, Mixed Hodge Structures & Arrangements`)
- **Contribution:** [#9864 — `contributions/2026-12-05_soltanpour_node_hodge_arrangements/NOTE.md`](../contributions/2026-12-05_soltanpour_node_hodge_arrangements/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10356` | **Lemma ID:** `LEM-2026-12-05-333316133`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_soltanpour_node_hodge_arrangements.py`, `-W error`, 52 exact Varchenko/deletion-restriction/OS-H^2 checks, sha256 `41a90180a9d01a1a032e10d31e68a4bd82f9a8a90ddd73b6a70fc6bb3e31c167`) + Lean 4.36.0 (`SoltanpourNodeHodgeArrangements.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `41a90180a9d01a1a032e10d31e68a4bd82f9a8a90ddd73b6a70fc6bb3e31c167`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Nonlinear deletion-restriction (`chi(C,t) = chi(C',t) - chi(C'',t)`): extends hyperplane characteristic polynomial recurrences and categorifications to arbitrary curve arrangements.
- Triple-point obstruction (`thm:triple_obstruction`): isolates k_x = 3 as the sharp boundary for simplified Orlik-Solomon cohomology factorization.
- Hodge-Tate criterion & weight Gr_4^W H^2: identifies dim Gr_4^W H^2 = psi in normal crossing and computes the exact higher-multiplicity correction.
