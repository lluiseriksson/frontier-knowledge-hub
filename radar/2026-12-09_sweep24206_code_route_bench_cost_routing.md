# Sweep #24206 — CodeRouteBench: A Quality-Constrained Benchmark for Cost-Optimal Model Routing in Coding Assistants (`arXiv:2612.10245`, Cycle #2640)

- **Date:** 2026-12-09
- **Paper:** *CodeRouteBench: A Quality-Constrained Benchmark for Cost-Optimal Model Routing in Coding Assistants*, `arXiv:2612.10245` (`Artificial Intelligence, LLM Coding Assistant Routing (cs.AI)`)
- **Contribution:** [#21875 — `contributions/2026-12-09_code_route_bench_cost_routing/NOTE.md`](../contributions/2026-12-09_code_route_bench_cost_routing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24111` | **Verifier SHA-256:** `387a988fa3f968ee7548062e8c5386a106b0a143696ecbfa06f10199b80968d7`
- **Verification:** **CLEAN PASS** — `python -W error verify_code_route_bench_cost_routing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CodeRouteBenchCostRouting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q token pricing, fallback-optimal m* routing saving, and tau-feasible CORate = 4/5 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including oracle_cost_le_fallback, strict_saving_iff, and token_cost_scale_zero_bias (ALL_ZERO_BAD)
