# Are Hypergraph Benchmarks Truly Higher Order? An Information Theoretic Evaluation (`arXiv:2612.10327`)

- **Cycle:** `#2614` | **Contrib:** `#21504` | **Sweep:** `#23735`
- **Opportunity ID:** `OPP-2026-12-09-23640`
- **Domain:** `Machine Learning, Hypergraph Learning & Information Theory (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_hypergraph_clique_label_info.py`](./verify_hypergraph_clique_label_info.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05af656847ef325dc549a2fb4ddb8e8af4105eccb2fa655dc35cc8f8dff2557a`
- **Lean 4.36.0 Module:** [`lean/HypergraphCliqueLabelInfo.lean`](./lean/HypergraphCliqueLabelInfo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies triangle-clique collision C(hg1)=C(hg2), label-sufficiency zero gap vs higher-order separation, and Jensen Brier risk gap L*(G)-L*(HG) = (p1-p2)^2/4 >= 0.

- Verified 3 exact clique-expansion collision, conditional mutual information / variance gap (1/4 vs 0), and Brier Jensen optimality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including jensen_brier_gap_identity, label_suff_zero_gap, and collision_loss_lower_bound (ALL_ZERO_BAD)
