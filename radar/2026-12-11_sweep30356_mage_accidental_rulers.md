# Sweep #30356 — MAGE: Metric Agentic Geometry Estimation using Accidental Rulers (`arXiv:2612.17342`, Cycle #3450)

- **Date:** 2026-12-11
- **Paper:** *MAGE: Metric Agentic Geometry Estimation using Accidental Rulers*, `arXiv:2612.17342` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#27205 — `contributions/2026-12-11_mage_accidental_rulers/NOTE.md`](../contributions/2026-12-11_mage_accidental_rulers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30261` | **Verifier SHA-256:** `06bfbbea4ada773ff1d8296f8346596e69d20148f033829a99eb5c6fba774e34`
- **Verification:** **CLEAN PASS** — `python -W error verify_mage_accidental_rulers.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MageAccidentalRulers.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q accidental-ruler suites confirming [-3/20 y, 23/20 y] extent margins, Student-t variance decomposition, and convex scale weight invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including support_extent_total_span, student_t_variance_sum_identity, and robust_weight_le_one (ALL_ZERO_BAD)
