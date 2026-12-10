# Sweep #25223 — Constant-factor approximations for minimum-cost k-connected spanning subgraphs (`arXiv:2612.09940`, Cycle #2767)

- **Date:** 2026-12-09
- **Paper:** *Constant-factor approximations for minimum-cost k-connected spanning subgraphs*, `arXiv:2612.09940` (`Combinatorial Optimization, k-Connected Subgraph Approximations (cs.DS)`)
- **Contribution:** [#22787 — `contributions/2026-12-09_kconnected_subgraphs_biset_lp/NOTE.md`](../contributions/2026-12-09_kconnected_subgraphs_biset_lp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25128` | **Verifier SHA-256:** `43ad6c0b55c1e2ba4c19a1894d4ecd162bbda4bf00e625069e9725769faaeb35`
- **Verification:** **CLEAN PASS** — `python -W error verify_kconnected_biset_lp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KConnectedSubgraphLP.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 196 biset crossing cut pairs, LP dual packing charge (12 <= 12), and directed/undirected guarantees (12 < 23 < 24)
- Formalized 20 Init-only Lean 4.36.0 theorems including deficiency_supermodular_from_cut, lp_charging_sum2, and degThresh_complement (ALL_ZERO_BAD)
