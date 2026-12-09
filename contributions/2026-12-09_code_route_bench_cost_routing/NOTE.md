# CodeRouteBench: A Quality-Constrained Benchmark for Cost-Optimal Model Routing in Coding Assistants (`arXiv:2612.10245`)

- **Cycle:** `#2640` | **Contrib:** `#21875` | **Sweep:** `#24206`
- **Opportunity ID:** `OPP-2026-12-09-24111`
- **Domain:** `Artificial Intelligence, LLM Coding Assistant Routing (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_code_route_bench_cost_routing.py`](./verify_code_route_bench_cost_routing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=387a988fa3f968ee7548062e8c5386a106b0a143696ecbfa06f10199b80968d7`
- **Lean 4.36.0 Module:** [`lean/CodeRouteBenchCostRouting.lean`](./lean/CodeRouteBenchCostRouting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quality-constrained optimal cost routing m*(x), CORate bounds, fallback cost dominance, and token-pricing monotonicity.

- Verified 3 exact-Q token pricing, fallback-optimal m* routing saving, and tau-feasible CORate = 4/5 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including oracle_cost_le_fallback, strict_saving_iff, and token_cost_scale_zero_bias (ALL_ZERO_BAD)
