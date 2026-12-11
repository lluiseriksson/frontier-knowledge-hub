# Characterising localised discreteness of disease progression in multiple sclerosis through guided perturbation (`arXiv:2612.17275`)

- **Cycle:** `#3506` | **Contrib:** `#27261` | **Sweep:** `#30412`
- **Opportunity ID:** `OPP-2026-12-11-30317`
- **Domain:** `Methodology (stat.ME); Quantitative Methods (q-bio.QM)`
- **Python Verifier (`-W error`):** [`verify_dpro_multiple_sclerosis_discreteness.py`](./verify_dpro_multiple_sclerosis_discreteness.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9b0a68a9912b91efb12a02106735c914bd396ca53c01328f9e71cb445a1b7e5c`
- **Lean 4.36.0 Module:** [`DproMultipleSclerosisDiscreteness.lean`](./DproMultipleSclerosisDiscreteness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dPRO discreteness index I_m^omega = (F_obs - F_cont) / (F_disc - F_cont) calibration in 2,310 MS patients, positive median guided F1 perturbation gain (eq:guided-gain), and longitudinal random-walk trajectory step identity (eq:continuous-generator).

- Verified 3 exact-Q longitudinal-disease suites confirming [0, 1] discreteness index calibration across N=2,310 MS trajectories and guided F1 median gain
- Formalized 20 Init-only Lean 4.36.0 theorems including ms_cohort_size_2310, continuous_generator_step, and discreteness_index_unit_bounds (ALL_ZERO_BAD)
