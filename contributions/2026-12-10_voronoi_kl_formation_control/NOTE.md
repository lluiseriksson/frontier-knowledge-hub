# Non-autonomous Optimal Formation Control of Multi-agent Systems via Voronoi Tessellation and Kullback-Leibler Divergence (`arXiv:2612.09834`)

- **Cycle:** `#2819` | **Contrib:** `#23209` | **Sweep:** `#25720`
- **Opportunity ID:** `OPP-2026-12-10-25625`
- **Domain:** `Multi-Agent Control & Information Geometry, Voronoi-KL Formation (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_voronoi_kld_formation.py`](./verify_voronoi_kld_formation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bb075ad9d8ef844934acb9a361ff869b7869940948be14bd7921981eedeabe7e`
- **Lean 4.36.0 Module:** [`lean/VoronoiKLDFormation.lean`](./lean/VoronoiKLDFormation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bessel covariance (mu=[3,3], tr=28/3, det=16), weighted 2D Steiner inertia decomposition (I_Omega=775/144), and unit-det KL spectral gap (25/36 > 0) + Voronoi cost 4.

- Verified 3 exact-Q suites covering Bessel sample covariance PSD invariants, 3-cell weighted Steiner parallel-axis identity, and unit-det Gaussian KL & Voronoi optimality
- Formalized 20 Init-only Lean 4.36.0 theorems including steiner_1d_parallel_axis, kl_unit_det_am_gm, and sample_mean_dev_sum_zero (ALL_ZERO_BAD)
