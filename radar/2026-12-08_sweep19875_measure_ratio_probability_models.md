# Sweep #19875 — Probability is not a percentage: measure, value and representation in probability models (`arXiv:2612.11325`, Cycle #1868)

- **Date:** 2026-12-08
- **Paper:** *Probability is not a percentage: measure, value and representation in probability models*, `arXiv:2612.11325` (`Probability Foundations & Measure Theory (stat.OT)`)
- **Contribution:** [#18379 — `contributions/2026-12-08_measure_ratio_probability_models/NOTE.md`](../contributions/2026-12-08_measure_ratio_probability_models/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19905` | **Verifier SHA-256:** `624bf4ba01b7995021f51091e51478936f4222f78173ba03770a68e72d34097b`
- **Verification:** **CLEAN PASS** — `python -W error verify_measure_ratio_probability_models.py` -> `CHECKS=18`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MeasureRatioProbabilityModels.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q normalized finite measure ratios, pointwise half-probability separation witnesses P1 != P2, Laplace counting probabilities, and Archimedean countable impossibilities
- Formalized 20 Init-only Lean 4.36.0 theorems for Archimedean impossibility exceedance ((den/num)+1)*num > den, Laplace partitions, and RN additivity (ALL_ZERO_BAD)
