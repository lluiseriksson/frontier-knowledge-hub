# EventFM: Zero-Shot Forecasting of What Happens When (`arXiv:2612.08454`)

- **Cycle:** `#3304` | **Contrib:** `#25889` | **Sweep:** `#28875`
- **Opportunity ID:** `OPP-2026-12-10-28780`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_eventfm_structural_point.py`](./verify_eventfm_structural_point.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3214988113d9f7174e02ab18d0608c76c1341df40049c96d23afcee159e21f14`
- **Lean 4.36.0 Module:** [`EventfmStructuralPoint.lean`](./EventfmStructuralPoint.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies subcritical 3-type linear Hawkes stationary intensity solve (I - Gamma) Lambda = mu_0 (prop:hawkes_containment), inter-event telescoping & quantile decoder [25/2, 53/4, 57/4] (eq:time_quantile_decoder), and exact joint factorization mass = 1 (eq:next_event_factorization).

- Verified 3 exact-Q point-process suites confirming subcritical Hawkes fixed-point solve, quantile monotonicity, and normalized joint event probabilities
- Formalized 20 Init-only Lean 4.36.0 theorems including inter_event_telescope, quantile_decoder_monotone, and joint_type_probability_sum (ALL_ZERO_BAD)
