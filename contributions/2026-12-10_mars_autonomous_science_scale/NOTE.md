# On the science of autonomous research and discovery I (`arXiv:2612.15488`)

- **Cycle:** `#3359` | **Contrib:** `#25944` | **Sweep:** `#28930`
- **Opportunity ID:** `OPP-2026-12-10-28835`
- **Domain:** `Artificial Intelligence (cs.AI); Disordered Systems and Neural Networks (cond-mat.dis-nn); Machine Learning (cs.LG); Multiagent Systems (cs.MA)`
- **Python Verifier (`-W error`):** [`verify_mars_autonomous_science_scale.py`](./verify_mars_autonomous_science_scale.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9c880eb991320eae7b81c5b496f8ae429d3076ee616fa4c431ddd8e32f3b15fb`
- **Lean 4.36.0 Module:** [`MarsAutonomousScienceScale.lean`](./MarsAutonomousScienceScale.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MARS normalized compute efficiency n * CE_n * TF_n = 1 and local exponents alpha + beta = 1 (eq:mars-normalized), Bernoulli efficiency cap CE_n <= 1, NK-landscape correlation decay rho(d) (eq:rough-app-nk-rho), and coupon-collector inclusion-exclusion CDF F_prop(4) = 1/12 & E[tau_1] = 11 (eq:mars-coupon).

- Verified 3 exact-Q multiagent research-scaling suites confirming MARS efficiency/speedup conservation, single-agent compute optimality CE_n < 1, NK correlation decay, and coupon-collector harmonic expectation
- Formalized 20 Init-only Lean 4.36.0 theorems including mars_compute_time_conservation, single_agent_efficiency_strict, and local_exponent_conservation (ALL_ZERO_BAD)
