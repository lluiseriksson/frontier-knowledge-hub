# Sweep #28902 — Count what repeats, spell what is rare: memories filled by counting mostly recall seen text (`arXiv:2612.08392`, Cycle #3331)

- **Date:** 2026-12-10
- **Paper:** *Count what repeats, spell what is rare: memories filled by counting mostly recall seen text*, `arXiv:2612.08392` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#25916 — `contributions/2026-12-10_count_spell_rare_memories/NOTE.md`](../contributions/2026-12-10_count_spell_rare_memories/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28807` | **Verifier SHA-256:** `53ebbd4cd52d962f12a3899f6d80d4e00e0270b25dcded58d9582745bc4d2487`
- **Verification:** **CLEAN PASS** — `python -W error verify_count_spell_rare_memories.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CountSpellRareMemories.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q LLM-memory suites confirming count shrinkage weighting, vocabulary drift ceiling 4/5 < 8/9, and rare-memory survival 343/512
- Formalized 20 Init-only Lean 4.36.0 theorems including softmax_drift_ratio_lt, spelling_residual_shift, and bernoulli_survival_step (ALL_ZERO_BAD)
