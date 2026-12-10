# Constant-factor approximations for minimum-cost k-connected spanning subgraphs (`arXiv:2612.09940`)

- **Cycle:** `#2767` | **Contrib:** `#22787` | **Sweep:** `#25223`
- **Opportunity ID:** `OPP-2026-12-09-25128`
- **Domain:** `Combinatorial Optimization, k-Connected Subgraph Approximations (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_kconnected_biset_lp.py`](./verify_kconnected_biset_lp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=43ad6c0b55c1e2ba4c19a1894d4ecd162bbda4bf00e625069e9725769faaeb35`
- **Lean 4.36.0 Module:** [`lean/KConnectedSubgraphLP.lean`](./lean/KConnectedSubgraphLP.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies biset deficiency supermodularity across 196 cut pairs, LP dual packing charge identity (12 <= 12), and directed/undirected ratios (12, 23).

- Verified 3 exact-Q suites over 196 biset crossing cut pairs, LP dual packing charge (12 <= 12), and directed/undirected guarantees (12 < 23 < 24)
- Formalized 20 Init-only Lean 4.36.0 theorems including deficiency_supermodular_from_cut, lp_charging_sum2, and degThresh_complement (ALL_ZERO_BAD)
