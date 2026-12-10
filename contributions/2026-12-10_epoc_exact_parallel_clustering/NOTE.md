# EPOC: Exact Parallel Online Clustering (`arXiv:2612.09859`)

- **Cycle:** `#2805` | **Contrib:** `#23195` | **Sweep:** `#25706`
- **Opportunity ID:** `OPP-2026-12-10-25611`
- **Domain:** `Parallel & Online Machine Learning, Exact Parallel Online Clustering (cs.LG, cs.DC)`
- **Python Verifier (`-W error`):** [`verify_epoc_clustering.py`](./verify_epoc_clustering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=527458b8b1371240b19a7e391a733f2bfdbef0c5b7eae98def218d83700cd2c8`
- **Lean 4.36.0 Module:** [`lean/EPOCExactClustering.lean`](./lean/EPOCExactClustering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact S_4 (24-perm) centroid order-invariance ([547/840, 371/1440, 217/240]), harmonic drift (275/224, gamma_128=1/131071), and speculative repair convergence.

- Verified 3 exact-Q suites covering 24-permutation online centroid order invariance, harmonic drift/Higham gamma_128 bounds, and strict-progress prefix repair
- Formalized 20 Init-only Lean 4.36.0 theorems including centroid_step_difference, cluster_split_margin, and batch_exact_count_pos (ALL_ZERO_BAD)
