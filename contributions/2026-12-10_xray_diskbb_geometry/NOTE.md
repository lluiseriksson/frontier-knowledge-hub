# A Detailed Spectral Study of the Black Hole X-ray Binary Candidate EP J182730.0-095633 with EP and NICER: The Additional Soft Component and Accretion Geometry (`arXiv:2612.08751`)

- **Cycle:** `#3215` | **Contrib:** `#25470` | **Sweep:** `#28341`
- **Opportunity ID:** `OPP-2026-12-10-28246`
- **Domain:** `High Energy Astrophysical Phenomena (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_xray_diskbb_geometry.py`](./verify_xray_diskbb_geometry.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6ec04bef9ae3324a129b2484b6d250d9f69f80c6cd5144c1f6a5c73119f75258`
- **Lean 4.36.0 Module:** [`XrayDiskbbGeometry.lean`](./XrayDiskbbGeometry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies disk blackbody normalization-radius relation N_diskbb = (R_in,app/D_10)^2 cos i eq:N_diskb_Rapp/eq:rin_rapp, flux scaling F = 75/16, and Benjamini-Hochberg FDR thresholds p_{(i)} <= i/400.

- Verified 3 exact-Q X-ray spectral geometry suites confirming exact R_in^2*cos(i) elimination identity, soft-flux scaling, and BH rejection thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including inner_radius_correction_pos, bh_threshold_monotone, and statistic_telescoping (ALL_ZERO_BAD)
