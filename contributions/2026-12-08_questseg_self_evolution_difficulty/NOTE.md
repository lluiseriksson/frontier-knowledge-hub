# QuestSeg: Learning to Ask and Answer for Reasoning Segmentation Through Self-Evolution (`arXiv:2612.11670`)

- **Cycle:** `#2093` | **Contrib:** `#18759` | **Sweep:** `#20545`
- **Opportunity ID:** `OPP-2026-12-08-20575`
- **Domain:** `Self-Evolving Reasoning Segmentation & Curriculum Difficulty (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_questseg_self_evolution_difficulty.py`](./verify_questseg_self_evolution_difficulty.py) — `CHECKS=14`, `OVERALL: ALL PASS`, `CERT_SHA256=d5394349232c0484aacc0756d7932214263427201c66e0c6d9b3d8b440f650b7`
- **Lean 4.36.0 Module:** [`lean/QuestsegSelfEvolutionDifficulty.lean`](./lean/QuestsegSelfEvolutionDifficulty.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies difficulty kernel 4c(1-c) in [0, 1] peaking at c=1/2 via 1-4c(1-c)=(2c-1)^2, majority gate c_d >= 1/2, and ternary reward bounds.

- Verified 14 exact-Q difficulty curve evaluations across [0, 1] and bounded ternary segmentation reward protocol {-1, 0, 1}
- Formalized 20 Init-only Lean 4.36.0 theorems including diffKern_gap_sq, diffKern_le_sq, and majority_double_half (ALL_ZERO_BAD)
