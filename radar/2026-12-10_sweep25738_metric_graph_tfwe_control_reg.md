# Sweep #25738 — Sharp regularity for vertex and Neumann controls of time-fractional waves on metric graphs (`arXiv:2612.09807`, Cycle #2837)

- **Date:** 2026-12-10
- **Paper:** *Sharp regularity for vertex and Neumann controls of time-fractional waves on metric graphs*, `arXiv:2612.09807` (`Metric Graph PDEs & Fractional Calculus, Time-Fractional Wave Control (math.AP, math.OC)`)
- **Contribution:** [#23227 — `contributions/2026-12-10_metric_graph_tfwe_control_reg/NOTE.md`](../contributions/2026-12-10_metric_graph_tfwe_control_reg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25643` | **Verifier SHA-256:** `2c05a1754660060e35a748147315b5c5339c70a966ea981b33836bbee37e1a69`
- **Verification:** **CLEAN PASS** — `python -W error verify_metric_graph_tfwe.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetricGraphTFWEReg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering fractional trace Sobolev exponent s_alpha, bilinear form decomposition B_t=s_t+L_t, and time-reversal involution
- Formalized 20 Init-only Lean 4.36.0 theorems including bilinear_symm_split_identity, time_reverse_involutive, and symmetric_form_symmetric_uv (ALL_ZERO_BAD)
