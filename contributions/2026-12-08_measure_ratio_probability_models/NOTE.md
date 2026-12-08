# Probability is not a percentage: measure, value and representation in probability models (`arXiv:2612.11325`)

- **Cycle:** `#1868` | **Contrib:** `#18379` | **Sweep:** `#19875`
- **Opportunity ID:** `OPP-2026-12-08-19905`
- **Domain:** `Probability Foundations & Measure Theory (stat.OT)`
- **Python Verifier (`-W error`):** [`verify_measure_ratio_probability_models.py`](./verify_measure_ratio_probability_models.py) — `CHECKS=18`, `OVERALL: ALL PASS`, `CERT_SHA256=624bf4ba01b7995021f51091e51478936f4222f78173ba03770a68e72d34097b`
- **Lean 4.36.0 Module:** [`lean/MeasureRatioProbabilityModels.lean`](./lean/MeasureRatioProbabilityModels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes finite measure-ratio isomorphism {R_nu} = {P}, Radon-Nikodym constant proportionality, pointwise non-identity, and countable/Lebesgue uniform impossibility.

- Verified exact Q normalized finite measure ratios, pointwise half-probability separation witnesses P1 != P2, Laplace counting probabilities, and Archimedean countable impossibilities
- Formalized 20 Init-only Lean 4.36.0 theorems for Archimedean impossibility exceedance ((den/num)+1)*num > den, Laplace partitions, and RN additivity (ALL_ZERO_BAD)
