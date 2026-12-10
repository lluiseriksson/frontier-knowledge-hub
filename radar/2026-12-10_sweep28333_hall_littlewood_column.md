# Sweep #28333 — Changing parameters in Hall--Littlewood functions: single column (`arXiv:2612.08773`, Cycle #3207)

- **Date:** 2026-12-10
- **Paper:** *Changing parameters in Hall--Littlewood functions: single column*, `arXiv:2612.08773` (`Combinatorics (math.CO)`)
- **Contribution:** [#25462 — `contributions/2026-12-10_hall_littlewood_column/NOTE.md`](../contributions/2026-12-10_hall_littlewood_column/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28238` | **Verifier SHA-256:** `9684db36d1b581d827261a2587cf5e1fdfe9ac8fb9985ca3833f920b48b64a78`
- **Verification:** **CLEAN PASS** — `python -W error verify_hall_littlewood_column.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HallLittlewoodColumn.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q symmetric-function suites confirming n=3 Kostka-Foulkes [3]!_q factorization, involutive descent reversal D^r, and principal weights v_1(j) + j = n
- Formalized 20 Init-only Lean 4.36.0 theorems including q_factorial_three_identity, reversal_involution, and descent_complement_bound (ALL_ZERO_BAD)
