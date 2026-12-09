# Sweep #23652 — Period and index of the generic polarized K3 surfaces (`arXiv:2612.10570`, Cycle #2531)

- **Date:** 2026-12-09
- **Paper:** *Period and index of the generic polarized K3 surfaces*, `arXiv:2612.10570` (`Algebraic Geometry, Polarized K3 Surfaces & Chow Zero-Cycle Index (math.AG)`)
- **Contribution:** [#21421 — `contributions/2026-12-09_k3_surface_period_index/NOTE.md`](../contributions/2026-12-09_k3_surface_period_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23557` | **Verifier SHA-256:** `c0823b58c886545744f158ec3bcd4876f3f73bed99863b8ed90fcb516d8f64d9`
- **Verification:** **CLEAN PASS** — `python -W error verify_k3_surface_period_index.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true K3SurfacePeriodIndex.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q K3 Chow zero-cycle index divisibility (24 % ind == 0) across g = 2..50 and polarized degree 2g-2 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including k3_deg_strict_monotone, deg_gcd_poly_factor, and k3_bv_index_div_g5 (ALL_ZERO_BAD)
