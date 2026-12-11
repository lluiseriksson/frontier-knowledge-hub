# Sweep #30871 — Anytime-Valid LLM Evaluation with Cost-Aware Adaptive Generation Depth (`arXiv:2612.17256`, Cycle #3520)

- **Date:** 2026-12-11
- **Paper:** *Anytime-Valid LLM Evaluation with Cost-Aware Adaptive Generation Depth*, `arXiv:2612.17256` (`Machine Learning (cs.LG); Computation and Language (cs.CL); Methodology (stat.ME); Machine Learning (stat.ML)`)
- **Contribution:** [#27635 — `contributions/2026-12-11_agrapa_llm_adaptive_depth/NOTE.md`](../contributions/2026-12-11_agrapa_llm_adaptive_depth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30331` | **Verifier SHA-256:** `665ff3d527757b0a41806e29b7057ede331c40f6da83ccd2eb0d2c5f7a48b916`
- **Verification:** **CLEAN PASS** — `python -W error verify_agrapa_llm_adaptive_depth.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AgrapaLlmAdaptiveDepth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sequential-evaluation suites confirming cluster variance monotonicity, e-process positivity lower bound >= eps, and HumanEval 1.1pp/1.5pp caps
- Formalized 20 Init-only Lean 4.36.0 theorems including agrapa_e_factor_pos, cluster_variance_above_between_task, and icc_odds_match_ratio (ALL_ZERO_BAD)
