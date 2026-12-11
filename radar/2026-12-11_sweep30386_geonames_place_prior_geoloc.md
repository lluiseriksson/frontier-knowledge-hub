# Sweep #30386 — Know Where Photos Don't: A Place-Knowledge Prior for Image Geolocation (`arXiv:2612.17307`, Cycle #3480)

- **Date:** 2026-12-11
- **Paper:** *Know Where Photos Don't: A Place-Knowledge Prior for Image Geolocation*, `arXiv:2612.17307` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#27235 — `contributions/2026-12-11_geonames_place_prior_geoloc/NOTE.md`](../contributions/2026-12-11_geonames_place_prior_geoloc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30291` | **Verifier SHA-256:** `6111532870cf0d50c27eff1cf0996514f899b13d3e2919a0b384d58f52669b9f`
- **Verification:** **CLEAN PASS** — `python -W error verify_geonames_place_prior_geoloc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GeonamesPlacePriorGeoloc.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q geolocation-prior suites confirming log-Z margin invariance across candidate cells, 15,850-cell MP-16 coverage counts, and 31/38 comparison wins
- Formalized 20 Init-only Lean 4.36.0 theorems including fusion_logz_difference_invariant, comparisons_31_of_38_gt_four_fifths, and text_prior_adds_rank_margin (ALL_ZERO_BAD)
