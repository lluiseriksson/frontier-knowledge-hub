# Sweep #18201 — Cluster-Swap Surface Code Decoders (`arXiv:2612.06400`, Cycle #1529)

- **Date:** 2026-12-08
- **Paper:** *Cluster Decoders Part I: Near-Optimality on the Surface Code*, `arXiv:2612.06400` (`Quantum Error Correction / Statistical Mechanics & Surface Codes (quant-ph, cond-mat.stat-mech)`)
- **Contribution:** [#17029 — `contributions/2026-12-08_cluster_decoder_swap_gas/NOTE.md`](../contributions/2026-12-08_cluster_decoder_swap_gas/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18231` | **Lemma ID:** `LEM-2026-12-08-333316888`
- **Verification:** **CLEAN PASS** — python -W error verify_cluster_decoder_swap_gas.py -> CHECKS=104/104, OVERALL: ALL PASS; lean -DwarningAsError=true ClusterDecoderSwapGas.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `6a6bf54fe2394ee4ebd1a8bae2c5a56f3799b99857d8185bfd2d887948d7cb51`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational linked-cluster expansion Z(S)/Z(empty) = sum_{P in Pi(S)} prod c(B) across all 16 syndromes of a 4-detector, 7-fault hypergraph DEM with nontrivial Z_2 vacuum
Exact Mobius inversion on partition lattice (Bell numbers B_1..B_4 = 1,2,5,15), Z_+- diagonalization dropping vacuum out of MLD sign, and local gauge invariance
Exact swap-gas polymer factorization rho_-(s) relative to lightest saddle-point clustering P^* plus surface code detector formula d*(d^2 - 1)
