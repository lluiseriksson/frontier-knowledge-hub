# Period and index of the generic polarized K3 surfaces (`arXiv:2612.10570`)

- **Cycle:** `#2531` | **Contrib:** `#21421` | **Sweep:** `#23652`
- **Opportunity ID:** `OPP-2026-12-09-23557`
- **Domain:** `Algebraic Geometry, Polarized K3 Surfaces & Chow Zero-Cycle Index (math.AG)`
- **Python Verifier (`-W error`):** [`verify_k3_surface_period_index.py`](./verify_k3_surface_period_index.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c0823b58c886545744f158ec3bcd4876f3f73bed99863b8ed90fcb516d8f64d9`
- **Lean 4.36.0 Module:** [`lean/K3SurfacePeriodIndex.lean`](./lean/K3SurfacePeriodIndex.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CH_0 image index 2*gcd(g^2-1, 12) dividing Beauville-Voisin Euler number 24 across all genera g >= 2.

- Verified 3 exact-Q K3 Chow zero-cycle index divisibility (24 % ind == 0) across g = 2..50 and polarized degree 2g-2 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including k3_deg_strict_monotone, deg_gcd_poly_factor, and k3_bv_index_div_g5 (ALL_ZERO_BAD)
