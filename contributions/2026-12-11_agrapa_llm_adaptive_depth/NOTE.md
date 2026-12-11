# Anytime-Valid LLM Evaluation with Cost-Aware Adaptive Generation Depth (`arXiv:2612.17256`)

- **Cycle:** `#3520` | **Contrib:** `#27635` | **Sweep:** `#30871`
- **Opportunity ID:** `OPP-2026-12-11-30331`
- **Domain:** `Machine Learning (cs.LG); Computation and Language (cs.CL); Methodology (stat.ME); Machine Learning (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_agrapa_llm_adaptive_depth.py`](./verify_agrapa_llm_adaptive_depth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=665ff3d527757b0a41806e29b7057ede331c40f6da83ccd2eb0d2c5f7a48b916`
- **Lean 4.36.0 Module:** [`AgrapaLlmAdaptiveDepth.lean`](./AgrapaLlmAdaptiveDepth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies clustered LLM evaluation aGRAPA e-process validity under predictable generation depth (prop:predictable_depth, bounded Y_g in [-1, 1], 0 <= lambda_g <= (1-eps)/(1+Delta_0)), variance depth v(J) = tau^2 + sigma^2/J & ICC ratio (1-rho)/rho, and effect-aware shrinkage J_EA* <= J_general*.

- Verified 3 exact-Q sequential-evaluation suites confirming cluster variance monotonicity, e-process positivity lower bound >= eps, and HumanEval 1.1pp/1.5pp caps
- Formalized 20 Init-only Lean 4.36.0 theorems including agrapa_e_factor_pos, cluster_variance_above_between_task, and icc_odds_match_ratio (ALL_ZERO_BAD)
