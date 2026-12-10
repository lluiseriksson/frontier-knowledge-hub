# Parameterized Complexity of Cutwidth and Imbalance (`arXiv:2612.15461`)

- **Cycle:** `#3384` | **Contrib:** `#26754` | **Sweep:** `#29845`
- **Opportunity ID:** `OPP-2026-12-10-29750`
- **Domain:** `Computational Complexity (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_cutwidth_imbalance_param.py`](./verify_cutwidth_imbalance_param.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c2f8b01d80c6ac138bb2c86e5cf5ff309faa26af347b8144df0ded3bec0453b4`
- **Lean 4.36.0 Module:** [`CutwidthImbalanceParam.lean`](./CutwidthImbalanceParam.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact graph layout invariants cw(K_4) = 4, cw(P_4) = 1 vs permutation cw = 3, even imbalance totals im(K_4) = 8 and im(P_4) = 2, and structural parameter separation nd(K_{2,3}) = tc(K_{2,3}) = 2 < vi(K_{2,3}) = 3 (def:nd, def:tc, def:vi).

- Verified 3 exact graph-layout suites confirming cutwidth/imbalance enumerations on K_4, P_4, and K_{2,3} structural parameter inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including vertex_integrity_split_bound, twin_cover_le_vertex_integrity, and layout_cut_edge_conservation (ALL_ZERO_BAD)
