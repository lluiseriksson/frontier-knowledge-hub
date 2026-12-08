# Sweep #20545 — QuestSeg: Learning to Ask and Answer for Reasoning Segmentation Through Self-Evolution (`arXiv:2612.11670`, Cycle #2093)

- **Date:** 2026-12-08
- **Paper:** *QuestSeg: Learning to Ask and Answer for Reasoning Segmentation Through Self-Evolution*, `arXiv:2612.11670` (`Self-Evolving Reasoning Segmentation & Curriculum Difficulty (cs.CV)`)
- **Contribution:** [#18759 — `contributions/2026-12-08_questseg_self_evolution_difficulty/NOTE.md`](../contributions/2026-12-08_questseg_self_evolution_difficulty/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20575` | **Verifier SHA-256:** `d5394349232c0484aacc0756d7932214263427201c66e0c6d9b3d8b440f650b7`
- **Verification:** **CLEAN PASS** — `python -W error verify_questseg_self_evolution_difficulty.py` -> `CHECKS=14`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuestsegSelfEvolutionDifficulty.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 14 exact-Q difficulty curve evaluations across [0, 1] and bounded ternary segmentation reward protocol {-1, 0, 1}
- Formalized 20 Init-only Lean 4.36.0 theorems including diffKern_gap_sq, diffKern_le_sq, and majority_double_half (ALL_ZERO_BAD)
