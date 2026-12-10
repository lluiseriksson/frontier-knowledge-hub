# MAICoS: A toolkit for the Molecular Analysis of Interfacial and Confined Systems (`arXiv:2612.15435`)

- **Cycle:** `#3408` | **Contrib:** `#26778` | **Sweep:** `#29869`
- **Opportunity ID:** `OPP-2026-12-10-29774`
- **Domain:** `Soft Condensed Matter (cond-mat.soft); Computational Physics (physics.comp-ph)`
- **Python Verifier (`-W error`):** [`verify_maicos_interfacial_analysis.py`](./verify_maicos_interfacial_analysis.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=941d33cd9df87e0860877031f1be0b26cd087e8a0caa0ab60ca54a7cedfdb340`
- **Lean 4.36.0 Module:** [`MaicosInterfacialAnalysis.lean`](./MaicosInterfacialAnalysis.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cylindrical dielectric dividing surface outward shift R_z^eff > R_g via positive excess layer & Gibbs surface mass conservation L_w*A*rho_bulk = N_w (eq:gds, eq:dds-cyl), Young-Laplace droplet compression Delta P = 2*gamma/R at gamma = 49 mN/m, and spherical coordination integral n_coord (eq:ncoord).

- Verified 3 exact-Q interfacial molecular-simulation suites confirming CNT dielectric surface outward shift, Young-Laplace gamma = 49 mN/m pressure scaling, and spherical shell coordination integral
- Formalized 20 Init-only Lean 4.36.0 theorems including annular_ring_area_pos, laplace_smaller_droplet_higher_pressure, and covariance_variance_nonneg (ALL_ZERO_BAD)
