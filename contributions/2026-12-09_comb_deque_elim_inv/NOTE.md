# Double-Ended Queues Based on Software Combining (`arXiv:2612.10963`)

- **Cycle:** `#2343` | **Contrib:** `#20079` | **Sweep:** `#22130`
- **Opportunity ID:** `OPP-2026-12-09-22160`
- **Domain:** `Concurrent Software-Combining Deques & Elimination (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_comb_deque_elim_inv.py`](./verify_comb_deque_elim_inv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=781293021e0f02e1a977bf809ac3cf65ab8cb3b24a9a7ee94e08118ee8e3789b`
- **Lean 4.36.0 Module:** [`lean/CombDequeElimInv.lean`](./lean/CombDequeElimInv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies software-combining double-ended queue push/pop elimination cancellation, size transitions, and left/right reversal duality.

- Verified 3 exact combining deque elimination traces confirming opposite-operation cancellation without list mutation
- Formalized 20 Init-only Lean 4.36.0 theorems including elim_left_pair, elim_right_pair, and deqR_rev_eq_deqL (ALL_ZERO_BAD)
