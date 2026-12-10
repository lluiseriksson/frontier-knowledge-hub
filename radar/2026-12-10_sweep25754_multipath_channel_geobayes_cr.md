# Sweep #25754 — Phases Shift, Geometry Persists: Learning Multipath Priors for High-Mobility Channel Recovery (`arXiv:2612.09693`, Cycle #2853)

- **Date:** 2026-12-10
- **Paper:** *Phases Shift, Geometry Persists: Learning Multipath Priors for High-Mobility Channel Recovery*, `arXiv:2612.09693` (`Wireless Signal Processing & Geometry, Multipath Channel Recovery (eess.SP)`)
- **Contribution:** [#23243 — `contributions/2026-12-10_multipath_channel_geobayes_cr/NOTE.md`](../contributions/2026-12-10_multipath_channel_geobayes_cr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25659` | **Verifier SHA-256:** `c2c052fc12e9d1f2304dc01543305ec4c32cd8383cdcb3d63eeb1e4e9a823dfa`
- **Verification:** **CLEAN PASS** — `python -W error verify_multipath_geobayes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultipathGeoBayesCR.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3-path Lagrange gap identity, destructive/constructive cross-power bounds [-Q^nc, (P-1)Q^nc], and delay peaks
- Formalized 20 Init-only Lean 4.36.0 theorems including coh_two_path_lagrange, coh_le_two_nc, and cro_ge_neg_nc_2d (ALL_ZERO_BAD)
