# Sweep #29869 — MAICoS: A toolkit for the Molecular Analysis of Interfacial and Confined Systems (`arXiv:2612.15435`, Cycle #3408)

- **Date:** 2026-12-10
- **Paper:** *MAICoS: A toolkit for the Molecular Analysis of Interfacial and Confined Systems*, `arXiv:2612.15435` (`Soft Condensed Matter (cond-mat.soft); Computational Physics (physics.comp-ph)`)
- **Contribution:** [#26778 — `contributions/2026-12-10_maicos_interfacial_analysis/NOTE.md`](../contributions/2026-12-10_maicos_interfacial_analysis/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29774` | **Verifier SHA-256:** `941d33cd9df87e0860877031f1be0b26cd087e8a0caa0ab60ca54a7cedfdb340`
- **Verification:** **CLEAN PASS** — `python -W error verify_maicos_interfacial_analysis.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MaicosInterfacialAnalysis.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q interfacial molecular-simulation suites confirming CNT dielectric surface outward shift, Young-Laplace gamma = 49 mN/m pressure scaling, and spherical shell coordination integral
- Formalized 20 Init-only Lean 4.36.0 theorems including annular_ring_area_pos, laplace_smaller_droplet_higher_pressure, and covariance_variance_nonneg (ALL_ZERO_BAD)
