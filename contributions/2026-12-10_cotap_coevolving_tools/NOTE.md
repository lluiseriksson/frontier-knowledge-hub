# CoTaP: Co-Evolving Tools and Policy for Medical VLM Agents (`arXiv:2612.09415`)

- **Cycle:** `#2965` | **Contrib:** `#24110` | **Sweep:** `#26756`
- **Opportunity ID:** `OPP-2026-12-10-26661`
- **Domain:** `Multimodal Agent Learning & Policy Co-Evolution (cs.LG; cs.AI)`
- **Python Verifier (`-W error`):** [`verify_cotap_tools.py`](./verify_cotap_tools.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c6d53e2aa349ca1899a825299a5e73497e68ed0d180e9ad89080a95eea3a2b3b`
- **Lean 4.36.0 Module:** [`CoTaPCoEvolvingTools.lean`](./CoTaPCoEvolvingTools.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies AM-GM pilot rollout weight bound w = lam*gamma*p/(p+gamma)^2 <= lam/4 eq:pilot_weight, zero-mean GRPO advantage conservation eq:grpo_advantage / eq:pooled_advantage, and positive tool admission gates eq:tool_gate.

- Verified 3 exact-Q suites covering centered GRPO advantage variance identities, rational pilot weight maxima, and M-rollout admission deltas
- Formalized 20 Init-only Lean 4.36.0 theorems including pilot_weight_am_gm, grpo_advantage_zero_sum_three, and grpo_variance_identity_two (ALL_ZERO_BAD)
