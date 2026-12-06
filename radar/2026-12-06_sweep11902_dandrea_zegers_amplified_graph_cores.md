# Sweep #11902 — Amplified Graph C*-Algebras as AF Cores of Cuntz-Krieger Algebras (`arXiv:2510.16430`, Cycle #1015)

- **Date:** 2026-12-06
- **Paper:** *On amplified graph C*-algebras as cores of Cuntz-Krieger algebras*, `arXiv:2510.16430` (`Operator Algebras, Noncommutative Geometry & Graph C*-Algebras`)
- **Contribution:** [#11171 — `contributions/2026-12-06_dandrea_zegers_amplified_graph_cores/NOTE.md`](../contributions/2026-12-06_dandrea_zegers_amplified_graph_cores/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11932` | **Lemma ID:** `LEM-2026-12-06-333316374`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dandrea_zegers_amplified_graph_cores.py`, `-W error`, 184 checks: exact DAG nilpotency, Neumann inverse Gamma^{-1}, and K_0^+ minimal-support separation checks) + Lean 4.36.0 (`DandreaZegersAmplifiedGraphCores.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5e1705e793b0581109dedd2ff72d1c59aeedb5492ed71836624b9011593f08e2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Amplified vs Cuntz-Krieger Core Isomorphism: establishes C^*(F_R) ~= C^*(E_R)^{U(1)} via Elliott's classification of dimension groups.
- Non-Isomorphic Classical vs Quantum Dimension Groups & Gr_q(2,4): isolates rank-0 positive bundles [1]-k[P_n] and realizes the CW-structure of Gr_q(2,4).
