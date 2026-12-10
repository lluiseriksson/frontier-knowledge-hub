# On a problem of Erdos and Tuza concerning hypergraph transversals (`arXiv:2612.09852`)

- **Cycle:** `#2809` | **Contrib:** `#23199` | **Sweep:** `#25710`
- **Opportunity ID:** `OPP-2026-12-10-25615`
- **Domain:** `Extremal Combinatorics & Hypergraph Transversals, Erdos-Tuza Conjecture (math.CO)`
- **Python Verifier (`-W error`):** [`verify_erdos_tuza_sigma.py`](./verify_erdos_tuza_sigma.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3c63afaa99cee0be1a4a4516c81777079db48028efe01dc9e6719d70fcab70dd`
- **Lean 4.36.0 Module:** [`lean/ErdosTuzaTransversals.lean`](./lean/ErdosTuzaTransversals.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Campbell sigma(H)=3s+1-14*tau >= 0 across 5 tau-critical 4-uniform families, explicit 6-vertex 3-edge tau=2 extremal (sigma=0), and Hall active-set bounds.

- Verified 3 exact-Q suites covering Henning-Yeo + Stehlik sigma >= 0 synthesis, exhaustive bitmask tau=2 tau-critical sigma=0 witness, and 3/14 vs 1/4 gap (1/28)
- Formalized 20 Init-only Lean 4.36.0 theorems including fromestablished_sigma_nonneg, sigma_lower_4_slack, and hall_two_components (ALL_ZERO_BAD)
