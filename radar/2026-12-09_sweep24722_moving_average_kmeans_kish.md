# Sweep #24722 — Why centroids starve: the averaging bias behind dead-cluster revival in moving-average k-means (`arXiv:2612.10064`, Cycle #2711)

- **Date:** 2026-12-09
- **Paper:** *Why centroids starve: the averaging bias behind dead-cluster revival in moving-average k-means*, `arXiv:2612.10064` (`Machine Learning, Moving-Average k-Means & Dead-Cluster Bias (cs.LG)`)
- **Contribution:** [#22316 — `contributions/2026-12-09_moving_average_kmeans_kish/NOTE.md`](../contributions/2026-12-09_moving_average_kmeans_kish/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24627` | **Verifier SHA-256:** `a752f5ccfa03afbde246a380d3f04a14bcf79a04dbb19e28cec13bc808d91b7f`
- **Verification:** **CLEAN PASS** — `python -W error verify_moving_average_kmeans.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MovingAverageKMeansKish.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 12 EMA Kish fixed points, 108 Hartigan cleared criteria, and 4 spectral participation ratios D in [1, d]
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_stationary_q_identity, ema_bounded_between, and participation_two_eigs_le (ALL_ZERO_BAD)
