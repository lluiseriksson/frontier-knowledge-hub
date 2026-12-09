# Sweep #23682 — Beyond The Natural Range Of Unambiguous-SAT (`arXiv:2612.10474`, Cycle #2561)

- **Date:** 2026-12-09
- **Paper:** *Beyond The Natural Range Of Unambiguous-SAT*, `arXiv:2612.10474` (`Computational Complexity, Precise CNF & Unambiguous-SAT Bounds (cs.CC)`)
- **Contribution:** [#21451 — `contributions/2026-12-09_unambiguous_sat_threshold/NOTE.md`](../contributions/2026-12-09_unambiguous_sat_threshold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23587` | **Verifier SHA-256:** `a814d70aad18b7494ee21ded0c120e6384508b490f896f046aa9f7e49750d37b`
- **Verification:** **CLEAN PASS** — `python -W error verify_unambiguous_sat_threshold.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UnambiguousSatThreshold.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact binomial sum identities for m(n)/f(n)/g(n)/q(n) across n=1..9 and literal occurrence threshold bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including occ_lower_bound_gt_q, sat_g_triple_q, and sat_g_strictly_below_f (ALL_ZERO_BAD)
