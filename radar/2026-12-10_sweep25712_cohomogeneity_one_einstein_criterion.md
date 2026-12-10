# Sweep #25712 — Examples of cohomogeneity one Einstein metrics via a structural criterion (`arXiv:2612.09848`, Cycle #2811)

- **Date:** 2026-12-10
- **Paper:** *Examples of cohomogeneity one Einstein metrics via a structural criterion*, `arXiv:2612.09848` (`Differential Geometry & Einstein Manifolds, Cohomogeneity One Metrics (math.DG)`)
- **Contribution:** [#23201 — `contributions/2026-12-10_cohomogeneity_one_einstein_criterion/NOTE.md`](../contributions/2026-12-10_cohomogeneity_one_einstein_criterion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25617` | **Verifier SHA-256:** `982b2e4ff42a5660b35b8e354b96dfaf60e66674e484d4794bae77f76ffad6a7`
- **Verification:** **CLEAN PASS** — `python -W error verify_coho1_einstein.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CohoOneEinstein.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering chi/chi_tilde structural triples, Einstein conservation Cauchy-Schwarz identity, and Wang-Ziller scalar curvature root A_crit
- Formalized 20 Init-only Lean 4.36.0 theorems including coho_cauchy_schwarz_identity, coho_cs_nonneg, and ricci_a_cancellation (ALL_ZERO_BAD)
