# Optimizing LLM Personas for the Two-Agent Divergent Association Task (`arXiv:2612.11008`)

- **Cycle:** `#2323` | **Contrib:** `#19669` | **Sweep:** `#21665`
- **Opportunity ID:** `OPP-2026-12-09-21695`
- **Domain:** `Anytime Martingale Confidence Bounds & Multi-Agent LLMs (cs.CL, cs.AI, cs.MA)`
- **Python Verifier (`-W error`):** [`verify_divergent_task_conf_width.py`](./verify_divergent_task_conf_width.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=faaf8beb92587de329e462e4e7ea5b6339fe67f281f9bd2e3c7f45f0a8971be9`
- **Lean 4.36.0 Module:** [`lean/DivergentTaskConfWidth.lean`](./lean/DivergentTaskConfWidth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strict monotonic decay of anytime martingale variance envelope (n + rho)/n^2 via (n+1)^2*(n+rho) - n^2*(n+1+rho) = n*(n+1) + rho*(2*n+1) > 0.

- Verified 3 exact-Q anytime confidence trajectories confirming strict shrinkage and positive log-ratio rho*delta^2 < n + rho
- Formalized 20 Init-only Lean 4.36.0 theorems including stepShrinkGap_eq_form, env_step_strict_decay, and logRatio_gt_one (ALL_ZERO_BAD)
