# Sweep #25720 — Non-autonomous Optimal Formation Control of Multi-agent Systems via Voronoi Tessellation and Kullback-Leibler Divergence (`arXiv:2612.09834`, Cycle #2819)

- **Date:** 2026-12-10
- **Paper:** *Non-autonomous Optimal Formation Control of Multi-agent Systems via Voronoi Tessellation and Kullback-Leibler Divergence*, `arXiv:2612.09834` (`Multi-Agent Control & Information Geometry, Voronoi-KL Formation (eess.SY)`)
- **Contribution:** [#23209 — `contributions/2026-12-10_voronoi_kl_formation_control/NOTE.md`](../contributions/2026-12-10_voronoi_kl_formation_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25625` | **Verifier SHA-256:** `bb075ad9d8ef844934acb9a361ff869b7869940948be14bd7921981eedeabe7e`
- **Verification:** **CLEAN PASS** — `python -W error verify_voronoi_kld_formation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VoronoiKLDFormation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Bessel sample covariance PSD invariants, 3-cell weighted Steiner parallel-axis identity, and unit-det Gaussian KL & Voronoi optimality
- Formalized 20 Init-only Lean 4.36.0 theorems including steiner_1d_parallel_axis, kl_unit_det_am_gm, and sample_mean_dev_sum_zero (ALL_ZERO_BAD)
