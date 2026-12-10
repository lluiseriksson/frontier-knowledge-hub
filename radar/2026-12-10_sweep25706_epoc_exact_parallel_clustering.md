# Sweep #25706 — EPOC: Exact Parallel Online Clustering (`arXiv:2612.09859`, Cycle #2805)

- **Date:** 2026-12-10
- **Paper:** *EPOC: Exact Parallel Online Clustering*, `arXiv:2612.09859` (`Parallel & Online Machine Learning, Exact Parallel Online Clustering (cs.LG, cs.DC)`)
- **Contribution:** [#23195 — `contributions/2026-12-10_epoc_exact_parallel_clustering/NOTE.md`](../contributions/2026-12-10_epoc_exact_parallel_clustering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25611` | **Verifier SHA-256:** `527458b8b1371240b19a7e391a733f2bfdbef0c5b7eae98def218d83700cd2c8`
- **Verification:** **CLEAN PASS** — `python -W error verify_epoc_clustering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EPOCExactClustering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 24-permutation online centroid order invariance, harmonic drift/Higham gamma_128 bounds, and strict-progress prefix repair
- Formalized 20 Init-only Lean 4.36.0 theorems including centroid_step_difference, cluster_split_margin, and batch_exact_count_pos (ALL_ZERO_BAD)
