# Know Where Photos Don't: A Place-Knowledge Prior for Image Geolocation (`arXiv:2612.17307`)

- **Cycle:** `#3480` | **Contrib:** `#27235` | **Sweep:** `#30386`
- **Opportunity ID:** `OPP-2026-12-11-30291`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_geonames_place_prior_geoloc.py`](./verify_geonames_place_prior_geoloc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6111532870cf0d50c27eff1cf0996514f899b13d3e2919a0b384d58f52669b9f`
- **Lean 4.36.0 Module:** [`GeonamesPlacePriorGeoloc.lean`](./GeonamesPlacePriorGeoloc.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies log-softmax GeoNames cell prior fusion s_model(y) + beta log p_text(cell(y)|v) exact pairwise-margin invariance to partition constant Z (eq:fusion), 15,850-cell 28%/59% spatial sparsity counts, and 31/38 comparison wins with +2.1..+11.5 gains at 750 km.

- Verified 3 exact-Q geolocation-prior suites confirming log-Z margin invariance across candidate cells, 15,850-cell MP-16 coverage counts, and 31/38 comparison wins
- Formalized 20 Init-only Lean 4.36.0 theorems including fusion_logz_difference_invariant, comparisons_31_of_38_gt_four_fifths, and text_prior_adds_rank_margin (ALL_ZERO_BAD)
