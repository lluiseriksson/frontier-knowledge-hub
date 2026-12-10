# Observability inequalities for heat equations with critical log-type Hausdorff content (`arXiv:2612.09649`)

- **Cycle:** `#2869` | **Contrib:** `#23634` | **Sweep:** `#26215`
- **Opportunity ID:** `OPP-2026-12-10-26120`
- **Domain:** `Analysis of PDEs, Log-Hausdorff Heat Observability (math.AP)`
- **Python Verifier (`-W error`):** [`verify_heat_observability_hausdorff.py`](./verify_heat_observability_hausdorff.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90d4a4e9c8a5365330c9aedb52addc90d720cdcaa1b5a7e22739b3662552c872`
- **Lean 4.36.0 Module:** [`HeatObservabilityLogHausdorff.lean`](./HeatObservabilityLogHausdorff.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies critical log-Hausdorff time blowup exponent 1/(2*beta - 1) across {4/3, 2, 3, 4} for beta in (1/2, 1), submultiplicative gauge h_beta(tr) <= t^{d-1}h_beta(r), and geometric spectral summability.

- Verified 3 exact-Q suites covering critical 1/(2*beta-1) growth, log-Hausdorff gauge monotonicity, analytic ellipticity sandwich, and partial sums < 4
- Formalized 20 Init-only Lean 4.36.0 theorems including critical_time_exponent_gt_one, gauge_log_denom_increases, and leb_robbiano_geom_partial_sum_lt_four (ALL_ZERO_BAD)
