# Why centroids starve: the averaging bias behind dead-cluster revival in moving-average k-means (`arXiv:2612.10064`)

- **Cycle:** `#2711` | **Contrib:** `#22316` | **Sweep:** `#24722`
- **Opportunity ID:** `OPP-2026-12-09-24627`
- **Domain:** `Machine Learning, Moving-Average k-Means & Dead-Cluster Bias (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_moving_average_kmeans.py`](./verify_moving_average_kmeans.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a752f5ccfa03afbde246a380d3f04a14bcf79a04dbb19e28cec13bc808d91b7f`
- **Lean 4.36.0 Module:** [`lean/MovingAverageKMeansKish.lean`](./lean/MovingAverageKMeansKish.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies stationary Kish effective window W = (2-alpha)*B/alpha, Hartigan swap criterion, and Lagrange participation dimension <= d.

- Verified 3 exact-Q suites over 12 EMA Kish fixed points, 108 Hartigan cleared criteria, and 4 spectral participation ratios D in [1, d]
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_stationary_q_identity, ema_bounded_between, and participation_two_eigs_le (ALL_ZERO_BAD)
