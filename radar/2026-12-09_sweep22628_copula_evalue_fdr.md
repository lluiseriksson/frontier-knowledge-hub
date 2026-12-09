# Sweep #22628 — Copula E-values for Conditional Independence, with Error Control on the Causal Skeleton (`arXiv:2612.10837`, Cycle #2396)

- **Date:** 2026-12-09
- **Paper:** *Copula E-values for Conditional Independence, with Error Control on the Causal Skeleton*, `arXiv:2612.10837` (`Copula E-Values & e-BH Causal Skeleton FDR Control (stat.ME)`)
- **Contribution:** [#20522 — `contributions/2026-12-09_copula_evalue_fdr/NOTE.md`](../contributions/2026-12-09_copula_evalue_fdr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22218` | **Verifier SHA-256:** `1f6e5d80082b5de52d8eeffcaded6b9c1ef5f127fa849a80372716db8b4a7c6b`
- **Verification:** **CLEAN PASS** — `python -W error verify_copula_evalue_fdr.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CopulaEvalueFdr.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q e-BH step-up FDR bound, doubly-robust rank-score expectation, and PIT uniformity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ebhCheck_nonneg_of_le, fdrNum_le_q_m, and evalue_mul_step_ge_one (ALL_ZERO_BAD)
