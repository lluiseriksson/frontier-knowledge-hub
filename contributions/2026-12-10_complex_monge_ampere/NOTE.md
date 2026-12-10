# Continuous Dirichlet Solvability for Complex Monge-Ampere Measures on Bounded Domains in C^n (`arXiv:2612.08986`)

- **Cycle:** `#3128` | **Contrib:** `#25018` | **Sweep:** `#27809`
- **Opportunity ID:** `OPP-2026-12-10-27714`
- **Domain:** `Complex Variables (math.CV)`
- **Python Verifier (`-W error`):** [`verify_complex_monge_ampere.py`](./verify_complex_monge_ampere.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6dcba9053bdb5c8c230385a5a56cca6202aea96678285c219f365e855e7bf546`
- **Lean 4.36.0 Module:** [`ComplexMongeAmpere.lean`](./ComplexMongeAmpere.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Perron-Bremermann subsolution barrier sandwich v + PB_f <= u_{f,mu} <= PB_f eq:mainbarriers, L^inf perturbation stability eq:directerrorbound, and bounded measure perturbation triangle cor:boundedperturbation.

- Verified 3 exact-Q pluripotential Dirichlet suites confirming barrier enclosure, explicit L^inf error domination, and measure perturbation metric triangle inequality
- Formalized 20 Init-only Lean 4.36.0 theorems including bounded_perturbation_sym_gap, perturbation_metric_triangle, and boundary_data_sup_shift (ALL_ZERO_BAD)
