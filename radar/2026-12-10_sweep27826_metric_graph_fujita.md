# Sweep #27826 — Sharp Fujita Criteria for Semilinear Heat Equations on Metric Graphs (`arXiv:2612.08928`, Cycle #3145)

- **Date:** 2026-12-10
- **Paper:** *Sharp Fujita Criteria for Semilinear Heat Equations on Metric Graphs*, `arXiv:2612.08928` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25035 — `contributions/2026-12-10_metric_graph_fujita/NOTE.md`](../contributions/2026-12-10_metric_graph_fujita/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27731` | **Verifier SHA-256:** `8a6102d22c2290bdb1cb0a1140facbce20ac2b906ed13b24a501fb1af52d6dc4`
- **Verification:** **CLEAN PASS** — `python -W error verify_metric_graph_fujita.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetricGraphFujita.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q metric-graph heat-semigroup suites confirming Fujita threshold (p_F - 1)*D = 2, C_4 Laplacian Markov decay, and alpha-shifted critical exponents
- Formalized 20 Init-only Lean 4.36.0 theorems including fujita_critical_cleared, inhomogeneous_alpha_cleared, and metric_graph_kirchhoff_sum (ALL_ZERO_BAD)
