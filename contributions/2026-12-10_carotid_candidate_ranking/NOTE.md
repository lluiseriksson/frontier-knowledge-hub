# Interpretable Candidate Ranking for Label-Efficient Carotid Ultrasound Annotation Assistance (`arXiv:2612.08596`)

- **Cycle:** `#3260` | **Contrib:** `#25515` | **Sweep:** `#28386`
- **Opportunity ID:** `OPP-2026-12-10-28291`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_carotid_candidate_ranking.py`](./verify_carotid_candidate_ranking.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9740e6e0b9dc8bf4fdc0f704d9a86bacf644db35b3531719296b8a16848f3409`
- **Lean 4.36.0 Module:** [`CarotidCandidateRanking.lean`](./CarotidCandidateRanking.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies carotid ring-interior contrast Delta_ring in (5, 6), contour gradient mean B(C) = 15, area prior plateau [9000, 18000] indicator A_prior = 1, and additive ranking separation > 21 vs < 6.

- Verified 3 exact-Q carotid ultrasound ranking suites confirming hyperechoic ring contrast, boundary gradient averaging, and plaque/lumen area-window separation
- Formalized 20 Init-only Lean 4.36.0 theorems including ring_contrast_positive, pre_score_additivity, and area_prior_plateau_mem (ALL_ZERO_BAD)
