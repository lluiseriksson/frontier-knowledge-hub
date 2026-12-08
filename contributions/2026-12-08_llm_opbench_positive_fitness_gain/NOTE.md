# LLM-OpBench: Efficient Benchmarking and Selection of LLM Operators for Automated Algorithm Design (`arXiv:2612.11438`)

- **Cycle:** `#2142` | **Contrib:** `#18808` | **Sweep:** `#20594`
- **Opportunity ID:** `OPP-2026-12-08-20624`
- **Domain:** `Evolutionary LLM Operator Selection & Rank Weights (cs.NE)`
- **Python Verifier (`-W error`):** [`verify_llm_opbench_positive_fitness_gain.py`](./verify_llm_opbench_positive_fitness_gain.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=d737d84f7d9202ea86228362fe56fd9d01a73011effb2e638b4056d018b5e998`
- **Lean 4.36.0 Module:** [`lean/LlmOpbenchPositiveFitnessGain.lean`](./lean/LlmOpbenchPositiveFitnessGain.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies zero-clamped operator improvement delta_f, nonnegative quality q(b, i) >= 0, and monotone geometric rank selection probabilities.

- Verified 4 exact-Q clamped improvement trajectories and geometric rank probability normalizations over ranks 1..4
- Formalized 20 Init-only Lean 4.36.0 theorems including posPart_mono, fitDelta_nonneg_of_beat, and fitDelta_zero_against_max (ALL_ZERO_BAD)
