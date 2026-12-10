# Count what repeats, spell what is rare: memories filled by counting mostly recall seen text (`arXiv:2612.08392`)

- **Cycle:** `#3331` | **Contrib:** `#25916` | **Sweep:** `#28902`
- **Opportunity ID:** `OPP-2026-12-10-28807`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_count_spell_rare_memories.py`](./verify_count_spell_rare_memories.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=53ebbd4cd52d962f12a3899f6d80d4e00e0270b25dcded58d9582745bc4d2487`
- **Lean 4.36.0 Module:** [`CountSpellRareMemories.lean`](./CountSpellRareMemories.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sub-unit memory count shrinkage 10/11 < 1 with spelling mean update [1, 1/4] (eq:readsimple, eq:spell), softmax drift ratio 4/5 < 8/9 (eq:drift), and binomial survival 5/8 < (7/8)^3 = 343/512 < 1 (eq:survive).

- Verified 3 exact-Q LLM-memory suites confirming count shrinkage weighting, vocabulary drift ceiling 4/5 < 8/9, and rare-memory survival 343/512
- Formalized 20 Init-only Lean 4.36.0 theorems including softmax_drift_ratio_lt, spelling_residual_shift, and bernoulli_survival_step (ALL_ZERO_BAD)
