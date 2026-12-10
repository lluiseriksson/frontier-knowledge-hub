# Sweep #27280 — MERLIN: A Benchmark for Adversarial Decision-Making under Imperfect Information (`arXiv:2612.09207`, Cycle #3044)

- **Date:** 2026-12-10
- **Paper:** *MERLIN: A Benchmark for Adversarial Decision-Making under Imperfect Information*, `arXiv:2612.09207` (`Machine Learning & Imperfect-Information Games (cs.LG)`)
- **Contribution:** [#24559 — `contributions/2026-12-10_merlin_imperfect_info/NOTE.md`](../contributions/2026-12-10_merlin_imperfect_info/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27185` | **Verifier SHA-256:** `2b7fa801194ded3dbb9cdfc8a41fd24ba0ffeecc7c7f716533eee7b0db7dbce9`
- **Verification:** **CLEAN PASS** — `python -W error verify_merlin_benchmark.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MERLINImperfectInfo.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial/Q suites covering exact MERLIN state-space formulas, graph belief masking dominance, and policy product normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including merlin_blue_card_coef, belief_prop_step_monotone, and autoregressive_two_step_norm (ALL_ZERO_BAD)
