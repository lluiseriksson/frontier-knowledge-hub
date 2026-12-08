# Sweep #20594 — LLM-OpBench: Efficient Benchmarking and Selection of LLM Operators for Automated Algorithm Design (`arXiv:2612.11438`, Cycle #2142)

- **Date:** 2026-12-08
- **Paper:** *LLM-OpBench: Efficient Benchmarking and Selection of LLM Operators for Automated Algorithm Design*, `arXiv:2612.11438` (`Evolutionary LLM Operator Selection & Rank Weights (cs.NE)`)
- **Contribution:** [#18808 — `contributions/2026-12-08_llm_opbench_positive_fitness_gain/NOTE.md`](../contributions/2026-12-08_llm_opbench_positive_fitness_gain/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20624` | **Verifier SHA-256:** `d737d84f7d9202ea86228362fe56fd9d01a73011effb2e638b4056d018b5e998`
- **Verification:** **CLEAN PASS** — `python -W error verify_llm_opbench_positive_fitness_gain.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LlmOpbenchPositiveFitnessGain.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q clamped improvement trajectories and geometric rank probability normalizations over ranks 1..4
- Formalized 20 Init-only Lean 4.36.0 theorems including posPart_mono, fitDelta_nonneg_of_beat, and fitDelta_zero_against_max (ALL_ZERO_BAD)
