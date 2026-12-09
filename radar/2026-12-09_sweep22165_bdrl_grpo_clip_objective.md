# Sweep #22165 — BDRL: Budget-Aware Dual-Fidelity Reinforcement Learning for De Novo Drug Design (`arXiv:2612.10870`, Cycle #2378)

- **Date:** 2026-12-09
- **Paper:** *BDRL: Budget-Aware Dual-Fidelity Reinforcement Learning for De Novo Drug Design*, `arXiv:2612.10870` (`Dual-Fidelity GRPO Molecular RL & Trust-Region Clipping (cs.AI, cs.LG)`)
- **Contribution:** [#20114 — `contributions/2026-12-09_bdrl_grpo_clip_objective/NOTE.md`](../contributions/2026-12-09_bdrl_grpo_clip_objective/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22195` | **Verifier SHA-256:** `0fce3e944404c1f8ebabdf435f94ec110811399585ab1d2a8a4aa5d6aa49d6bb`
- **Verification:** **CLEAN PASS** — `python -W error verify_bdrl_grpo_clip_objective.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BdrlGrpoClipObjective.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q GRPO trust-region clip dominance, monotone docking sigmoid reward, and KL penalty checks
- Formalized 20 Init-only Lean 4.36.0 theorems including grpoTerm_le_hi_pos, clipI_idempotent, and klRegObj_anti_kl (ALL_ZERO_BAD)
