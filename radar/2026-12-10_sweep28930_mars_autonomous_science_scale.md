# Sweep #28930 — On the science of autonomous research and discovery I (`arXiv:2612.15488`, Cycle #3359)

- **Date:** 2026-12-10
- **Paper:** *On the science of autonomous research and discovery I*, `arXiv:2612.15488` (`Artificial Intelligence (cs.AI); Disordered Systems and Neural Networks (cond-mat.dis-nn); Machine Learning (cs.LG); Multiagent Systems (cs.MA)`)
- **Contribution:** [#25944 — `contributions/2026-12-10_mars_autonomous_science_scale/NOTE.md`](../contributions/2026-12-10_mars_autonomous_science_scale/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28835` | **Verifier SHA-256:** `9c880eb991320eae7b81c5b496f8ae429d3076ee616fa4c431ddd8e32f3b15fb`
- **Verification:** **CLEAN PASS** — `python -W error verify_mars_autonomous_science_scale.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MarsAutonomousScienceScale.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multiagent research-scaling suites confirming MARS efficiency/speedup conservation, single-agent compute optimality CE_n < 1, NK correlation decay, and coupon-collector harmonic expectation
- Formalized 20 Init-only Lean 4.36.0 theorems including mars_compute_time_conservation, single_agent_efficiency_strict, and local_exponent_conservation (ALL_ZERO_BAD)
