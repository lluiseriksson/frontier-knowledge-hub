# Sweep #30365 — Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? (`arXiv:2612.17333`, Cycle #3459)

- **Date:** 2026-12-11
- **Paper:** *Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?*, `arXiv:2612.17333` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#27214 — `contributions/2026-12-11_mini_frontier_lab_benchmark/NOTE.md`](../contributions/2026-12-11_mini_frontier_lab_benchmark/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30270` | **Verifier SHA-256:** `246633531c6860d6a8ae39d12be89b46f4254e114b6f6a7f637bf26905c62241`
- **Verification:** **CLEAN PASS** — `python -W error verify_mini_frontier_lab_benchmark.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MiniFrontierLabBenchmark.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q RSI-benchmark suites confirming 5+24=29 task structure, 17/500 (3.4%) < 1/29 expectation arithmetic, and 5-stage chain-of-environments probability compounding
- Formalized 20 Init-only Lean 4.36.0 theorems including mfl_pass1_17_500_lt_one_29th, chain_bottleneck_two_stages, and frontier_bar_pass_margin (ALL_ZERO_BAD)
