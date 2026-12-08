# Arbitrary Wave Compounding for 4D Transcranial Functional Ultrasound Imaging (`arXiv:2612.11589`)

- **Cycle:** `#2063` | **Contrib:** `#18574` | **Sweep:** `#20070`
- **Opportunity ID:** `OPP-2026-12-08-20100`
- **Domain:** `Ultrafast Ultrasound Beamforming & 3D Wave Geometry (physics.med-ph)`
- **Python Verifier (`-W error`):** [`verify_arbitrary_wave_compounding_tof.py`](./verify_arbitrary_wave_compounding_tof.py) — `CHECKS=24`, `OVERALL: ALL PASS`, `CERT_SHA256=38029b8859f20db291471a711b2f28558ea0664523f8587ddbf9839595897446`
- **Lean 4.36.0 Module:** [`lean/ArbitraryWaveCompoundingTof.lean`](./lean/ArbitraryWaveCompoundingTof.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3D time-of-flight delay-and-sum receive legs c^2 tau_rx^2 = ||r-r_i||^2, quadratic triangle bounds, and geometric transmit min-arrival enclosures.

- Verified 24 exact-Q 3D array distance symmetries, pairwise Cauchy-Schwarz triangle inequalities, and geometric TOF lower bounds at c=1540 m/s
- Formalized 20 Init-only Lean 4.36.0 theorems including awc_quad_double, awc_triangle_sq1, and sqDist3_symm (ALL_ZERO_BAD)
