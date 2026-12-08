# TunnelWeave: Semantic-Spatial Vision-Language Coupling for Prompt-Free Grounding and Reporting of Tunnel Defects (`arXiv:2612.11248`)

- **Cycle:** `#2229` | **Contrib:** `#18895` | **Sweep:** `#20681`
- **Opportunity ID:** `OPP-2026-12-08-20711`
- **Domain:** `Vision-Language Tunnel Defect Grounding & Cross-Modal Attention (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_tunnel_weave_token_sequence_partition.py`](./verify_tunnel_weave_token_sequence_partition.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=61fb0496e81356302629cbe80ffcf39f2c27b30d8ad6588133f7359234331f18`
- **Lean 4.36.0 Module:** [`lean/TunnelWeaveTokenSequencePartition.lean`](./lean/TunnelWeaveTokenSequencePartition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies prompt-free multimodal sequence length partition L_pre + 2 L_z + L_post and AM-GM cross-attention pair bound 4 L_v L_s <= (L_v + L_s)^2.

- Verified 3 exact-Q multimodal token partitions confirming exact AM-GM cross-modal attention slack (L_v - L_s)^2 >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including amgmSlack_eq_diff_sq, amgm_ineq, and seqTot_eq_compact (ALL_ZERO_BAD)
