# Sweep #28386 — Interpretable Candidate Ranking for Label-Efficient Carotid Ultrasound Annotation Assistance (`arXiv:2612.08596`, Cycle #3260)

- **Date:** 2026-12-10
- **Paper:** *Interpretable Candidate Ranking for Label-Efficient Carotid Ultrasound Annotation Assistance*, `arXiv:2612.08596` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#25515 — `contributions/2026-12-10_carotid_candidate_ranking/NOTE.md`](../contributions/2026-12-10_carotid_candidate_ranking/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28291` | **Verifier SHA-256:** `9740e6e0b9dc8bf4fdc0f704d9a86bacf644db35b3531719296b8a16848f3409`
- **Verification:** **CLEAN PASS** — `python -W error verify_carotid_candidate_ranking.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CarotidCandidateRanking.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q carotid ultrasound ranking suites confirming hyperechoic ring contrast, boundary gradient averaging, and plaque/lumen area-window separation
- Formalized 20 Init-only Lean 4.36.0 theorems including ring_contrast_positive, pre_score_additivity, and area_prior_plateau_mem (ALL_ZERO_BAD)
