# Sweep #27253 — A Note on Retracts of Doubles of Free Groups (`arXiv:2612.09290`, Cycle #3017)

- **Date:** 2026-12-10
- **Paper:** *A Note on Retracts of Doubles of Free Groups*, `arXiv:2612.09290` (`Geometric Group Theory (math.GR)`)
- **Contribution:** [#24532 — `contributions/2026-12-10_free_double_retracts/NOTE.md`](../contributions/2026-12-10_free_double_retracts/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27158` | **Verifier SHA-256:** `dc88b4a78b4a861fcf5eee595573ea531c11408bd8cd9ef0f57199220365f597`
- **Verification:** **CLEAN PASS** — `python -W error verify_free_double_retracts.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FreeDoubleRetracts.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact free-word/combinatorial suites covering F_2 retraction homomorphisms, distinct-word power separation, and Bass-Serre double rank formulas
- Formalized 20 Init-only Lean 4.36.0 theorems including euler_double_identity, schreier_rank_step, and abelian_conjugate_invariant (ALL_ZERO_BAD)
