# Sweep #30913 — The Power of Depth in QAOA (`arXiv:2612.17208`, Cycle #3562)

- **Date:** 2026-12-11
- **Paper:** *The Power of Depth in QAOA*, `arXiv:2612.17208` (`Quantum Physics (quant-ph); Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#27677 — `contributions/2026-12-11_qaoa_depth_query_hierarchy/NOTE.md`](../contributions/2026-12-11_qaoa_depth_query_hierarchy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30373` | **Verifier SHA-256:** `d5f378cb825b9c87b18a0be63cbf876e07a75d6fd9063b9985cc1638adac0698`
- **Verification:** **CLEAN PASS** — `python -W error verify_qaoa_depth_query_hierarchy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QaoaDepthQueryHierarchy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-hierarchy suites confirming N = m*(2^p - 1) dyadic partition, effective time matrix 2^{j-i}, and parity-state normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_width_partition_geom, effective_time_diag_identity, and probability_complement_hit_miss (ALL_ZERO_BAD)
