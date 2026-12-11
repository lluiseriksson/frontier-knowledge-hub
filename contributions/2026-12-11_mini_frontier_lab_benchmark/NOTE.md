# Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? (`arXiv:2612.17333`)

- **Cycle:** `#3459` | **Contrib:** `#27214` | **Sweep:** `#30365`
- **Opportunity ID:** `OPP-2026-12-11-30270`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_mini_frontier_lab_benchmark.py`](./verify_mini_frontier_lab_benchmark.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=246633531c6860d6a8ae39d12be89b46f4254e114b6f6a7f637bf26905c62241`
- **Lean 4.36.0 Module:** [`MiniFrontierLabBenchmark.lean`](./MiniFrontierLabBenchmark.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 29-task benchmark partition (5 full-loop chain-of-environments + 24 standalone) on an 8-GPU node across 8 frontier models, exact pass@1 ceiling 17/500 * 29 = 493/500 < 1 (single-task ceiling gap), and 5-stage sequential chain compounding & pass@4 bound.

- Verified 3 exact-Q RSI-benchmark suites confirming 5+24=29 task structure, 17/500 (3.4%) < 1/29 expectation arithmetic, and 5-stage chain-of-environments probability compounding
- Formalized 20 Init-only Lean 4.36.0 theorems including mfl_pass1_17_500_lt_one_29th, chain_bottleneck_two_stages, and frontier_bar_pass_margin (ALL_ZERO_BAD)
