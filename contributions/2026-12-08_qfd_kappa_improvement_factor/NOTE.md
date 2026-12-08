# Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths (`arXiv:2612.11172`)

- **Cycle:** `#2251` | **Contrib:** `#19187` | **Sweep:** `#21148`
- **Opportunity ID:** `OPP-2026-12-08-21178`
- **Domain:** `Q-Filtered LLM Decoding & Policy Improvement Bounds (cs.LG, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_qfd_kappa_improvement_factor.py`](./verify_qfd_kappa_improvement_factor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8aa7dc15e910fe5bb017d0e166d5548af1ace8389d2fbbad3c7839bb0640a5cf`
- **Lean 4.36.0 Module:** [`lean/QfdKappaImprovementFactor.lean`](./lean/QfdKappaImprovementFactor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Q-Filtered Decoding per-state factor kappa_S(u,v) surplus (1-u) - D = (1-V)(v-u) >= 0 (u <= v) and Lemma kappa-monotone.

- Verified 3 exact-Q QFD policy distributions confirming kappa >= 1 iff u <= v and exact linear surplus identity
- Formalized 20 Init-only Lean 4.36.0 theorems including kappaSurplus_factored, kappaDen_le_numer, and kappaSurplus_anti_v (ALL_ZERO_BAD)
