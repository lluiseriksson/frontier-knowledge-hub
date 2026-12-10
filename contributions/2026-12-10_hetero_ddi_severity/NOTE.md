# HeteroDDI: Heterogeneous Graph Learning for Iatrogenic Drug-Drug Interaction Severity Prediction (`arXiv:2612.08413`)

- **Cycle:** `#3324` | **Contrib:** `#25909` | **Sweep:** `#28895`
- **Opportunity ID:** `OPP-2026-12-10-28800`
- **Domain:** `Artificial Intelligence / Machine Learning (cs.AI; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_hetero_ddi_severity.py`](./verify_hetero_ddi_severity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=36598cc90fa51c566bc891055fda086f64340b0396fc117f21d61302bee9c73b`
- **Lean 4.36.0 Module:** [`HeteroDdiSeverity.lean`](./HeteroDdiSeverity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tripartite graph node partition |V| = N_d + N_t + N_m = 9 (eq:nodes), scaled bilinear QKV attention scores [7/2, 2, -11/2] with normalized weights summing to 1 (eq:QKV, eq:attn), and skip-residual conservation (eq:residual).

- Verified 3 exact-Q biomedical graph-ML suites confirming disjoint tripartite partition size 9, masked attention monotonicity, and residual embedding balance
- Formalized 20 Init-only Lean 4.36.0 theorems including tripartite_vertex_partition, residual_skip_connection, and masked_attention_suppression (ALL_ZERO_BAD)
