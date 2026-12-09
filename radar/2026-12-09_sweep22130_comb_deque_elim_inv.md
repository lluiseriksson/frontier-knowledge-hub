# Sweep #22130 — Double-Ended Queues Based on Software Combining (`arXiv:2612.10963`, Cycle #2343)

- **Date:** 2026-12-09
- **Paper:** *Double-Ended Queues Based on Software Combining*, `arXiv:2612.10963` (`Concurrent Software-Combining Deques & Elimination (cs.DC)`)
- **Contribution:** [#20079 — `contributions/2026-12-09_comb_deque_elim_inv/NOTE.md`](../contributions/2026-12-09_comb_deque_elim_inv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22160` | **Verifier SHA-256:** `781293021e0f02e1a977bf809ac3cf65ab8cb3b24a9a7ee94e08118ee8e3789b`
- **Verification:** **CLEAN PASS** — `python -W error verify_comb_deque_elim_inv.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CombDequeElimInv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combining deque elimination traces confirming opposite-operation cancellation without list mutation
- Formalized 20 Init-only Lean 4.36.0 theorems including elim_left_pair, elim_right_pair, and deqR_rev_eq_deqL (ALL_ZERO_BAD)
