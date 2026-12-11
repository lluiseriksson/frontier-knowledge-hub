# Sweep #30412 — Characterising localised discreteness of disease progression in multiple sclerosis through guided perturbation (`arXiv:2612.17275`, Cycle #3506)

- **Date:** 2026-12-11
- **Paper:** *Characterising localised discreteness of disease progression in multiple sclerosis through guided perturbation*, `arXiv:2612.17275` (`Methodology (stat.ME); Quantitative Methods (q-bio.QM)`)
- **Contribution:** [#27261 — `contributions/2026-12-11_dpro_multiple_sclerosis_discreteness/NOTE.md`](../contributions/2026-12-11_dpro_multiple_sclerosis_discreteness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30317` | **Verifier SHA-256:** `9b0a68a9912b91efb12a02106735c914bd396ca53c01328f9e71cb445a1b7e5c`
- **Verification:** **CLEAN PASS** — `python -W error verify_dpro_multiple_sclerosis_discreteness.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DproMultipleSclerosisDiscreteness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q longitudinal-disease suites confirming [0, 1] discreteness index calibration across N=2,310 MS trajectories and guided F1 median gain
- Formalized 20 Init-only Lean 4.36.0 theorems including ms_cohort_size_2310, continuous_generator_step, and discreteness_index_unit_bounds (ALL_ZERO_BAD)
