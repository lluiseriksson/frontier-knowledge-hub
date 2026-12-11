# The Power of Depth in QAOA (`arXiv:2612.17208`)

- **Cycle:** `#3562` | **Contrib:** `#27677` | **Sweep:** `#30913`
- **Opportunity ID:** `OPP-2026-12-11-30373`
- **Domain:** `Quantum Physics (quant-ph); Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_qaoa_depth_query_hierarchy.py`](./verify_qaoa_depth_query_hierarchy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d5f378cb825b9c87b18a0be63cbf876e07a75d6fd9063b9985cc1638adac0698`
- **Lean 4.36.0 Module:** [`QaoaDepthQueryHierarchy.lean`](./QaoaDepthQueryHierarchy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies constant-depth QAOA query-complexity hierarchy constructions (eq:intro-width, eq:intro-effective-time, eq:intro-parity-representation): N = m*(2^p - 1) dyadic register partition, effective schedule ratio (4*beta_j*w_i)/pi = 2^{j-i}, and uniform parity subspace normalization.

- Verified 3 exact-Q quantum-hierarchy suites confirming N = m*(2^p - 1) dyadic partition, effective time matrix 2^{j-i}, and parity-state normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_width_partition_geom, effective_time_diag_identity, and probability_complement_hit_miss (ALL_ZERO_BAD)
