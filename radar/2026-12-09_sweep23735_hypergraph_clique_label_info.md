# Sweep #23735 — Are Hypergraph Benchmarks Truly Higher Order? An Information Theoretic Evaluation (`arXiv:2612.10327`, Cycle #2614)

- **Date:** 2026-12-09
- **Paper:** *Are Hypergraph Benchmarks Truly Higher Order? An Information Theoretic Evaluation*, `arXiv:2612.10327` (`Machine Learning, Hypergraph Learning & Information Theory (cs.LG)`)
- **Contribution:** [#21504 — `contributions/2026-12-09_hypergraph_clique_label_info/NOTE.md`](../contributions/2026-12-09_hypergraph_clique_label_info/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23640` | **Verifier SHA-256:** `05af656847ef325dc549a2fb4ddb8e8af4105eccb2fa655dc35cc8f8dff2557a`
- **Verification:** **CLEAN PASS** — `python -W error verify_hypergraph_clique_label_info.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HypergraphCliqueLabelInfo.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact clique-expansion collision, conditional mutual information / variance gap (1/4 vs 0), and Brier Jensen optimality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including jensen_brier_gap_identity, label_suff_zero_gap, and collision_loss_lower_bound (ALL_ZERO_BAD)
