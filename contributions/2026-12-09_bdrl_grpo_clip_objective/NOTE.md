# BDRL: Budget-Aware Dual-Fidelity Reinforcement Learning for De Novo Drug Design (`arXiv:2612.10870`)

- **Cycle:** `#2378` | **Contrib:** `#20114` | **Sweep:** `#22165`
- **Opportunity ID:** `OPP-2026-12-09-22195`
- **Domain:** `Dual-Fidelity GRPO Molecular RL & Trust-Region Clipping (cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_bdrl_grpo_clip_objective.py`](./verify_bdrl_grpo_clip_objective.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0fce3e944404c1f8ebabdf435f94ec110811399585ab1d2a8a4aa5d6aa49d6bb`
- **Lean 4.36.0 Module:** [`lean/BdrlGrpoClipObjective.lean`](./lean/BdrlGrpoClipObjective.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies GRPO pessimistic surrogate dominance min(rho*A, clip(rho)*A) <= rho*A, clip idempotence, and KL-regularized objective anti-monotonicity.

- Verified 3 exact-Q GRPO trust-region clip dominance, monotone docking sigmoid reward, and KL penalty checks
- Formalized 20 Init-only Lean 4.36.0 theorems including grpoTerm_le_hi_pos, clipI_idempotent, and klRegObj_anti_kl (ALL_ZERO_BAD)
