# Sweep #21148 — Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths (`arXiv:2612.11172`, Cycle #2251)

- **Date:** 2026-12-08
- **Paper:** *Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths*, `arXiv:2612.11172` (`Q-Filtered LLM Decoding & Policy Improvement Bounds (cs.LG, stat.ML)`)
- **Contribution:** [#19187 — `contributions/2026-12-08_qfd_kappa_improvement_factor/NOTE.md`](../contributions/2026-12-08_qfd_kappa_improvement_factor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21178` | **Verifier SHA-256:** `8aa7dc15e910fe5bb017d0e166d5548af1ace8389d2fbbad3c7839bb0640a5cf`
- **Verification:** **CLEAN PASS** — `python -W error verify_qfd_kappa_improvement_factor.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QfdKappaImprovementFactor.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q QFD policy distributions confirming kappa >= 1 iff u <= v and exact linear surplus identity
- Formalized 20 Init-only Lean 4.36.0 theorems including kappaSurplus_factored, kappaDen_le_numer, and kappaSurplus_anti_v (ALL_ZERO_BAD)
