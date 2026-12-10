# Sharp Fujita Criteria for Semilinear Heat Equations on Metric Graphs (`arXiv:2612.08928`)

- **Cycle:** `#3145` | **Contrib:** `#25035` | **Sweep:** `#27826`
- **Opportunity ID:** `OPP-2026-12-10-27731`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_metric_graph_fujita.py`](./verify_metric_graph_fujita.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8a6102d22c2290bdb1cb0a1140facbce20ac2b906ed13b24a501fb1af52d6dc4`
- **Lean 4.36.0 Module:** [`MetricGraphFujita.lean`](./MetricGraphFujita.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies metric-graph Fujita critical exponent p_F = 1 + 2/D eq1.3, C_4 Laplacian semigroup L^1 conservation and spectral-gap decay eq1.4, and inhomogeneous forcing exponent p_c = 1 + 2*(1+alpha)/D eq1.7.

- Verified 3 exact-Q metric-graph heat-semigroup suites confirming Fujita threshold (p_F - 1)*D = 2, C_4 Laplacian Markov decay, and alpha-shifted critical exponents
- Formalized 20 Init-only Lean 4.36.0 theorems including fujita_critical_cleared, inhomogeneous_alpha_cleared, and metric_graph_kirchhoff_sum (ALL_ZERO_BAD)
