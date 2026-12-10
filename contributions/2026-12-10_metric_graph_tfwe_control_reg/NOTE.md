# Sharp regularity for vertex and Neumann controls of time-fractional waves on metric graphs (`arXiv:2612.09807`)

- **Cycle:** `#2837` | **Contrib:** `#23227` | **Sweep:** `#25738`
- **Opportunity ID:** `OPP-2026-12-10-25643`
- **Domain:** `Metric Graph PDEs & Fractional Calculus, Time-Fractional Wave Control (math.AP, math.OC)`
- **Python Verifier (`-W error`):** [`verify_metric_graph_tfwe.py`](./verify_metric_graph_tfwe.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2c05a1754660060e35a748147315b5c5339c70a966ea981b33836bbee37e1a69`
- **Lean 4.36.0 Module:** [`MetricGraphTFWEReg.lean`](./MetricGraphTFWEReg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies critical trace exponent s_alpha=(2-alpha)/4 in (0, 1/4) strictly antitone on (1,2), symmetric/drift bilinear splitting B_t=s_t+L_t, graph trace constant C_Gamma=4, and time-reversal involution.

- Verified 3 exact-Q suites covering fractional trace Sobolev exponent s_alpha, bilinear form decomposition B_t=s_t+L_t, and time-reversal involution
- Formalized 20 Init-only Lean 4.36.0 theorems including bilinear_symm_split_identity, time_reverse_involutive, and symmetric_form_symmetric_uv (ALL_ZERO_BAD)
