# Prior-informed Design: Text-to-Design Generation with Multimodal Priors (`arXiv:2612.10989`)

- **Cycle:** `#2330` | **Contrib:** `#19676` | **Sweep:** `#21672`
- **Opportunity ID:** `OPP-2026-12-09-21702`
- **Domain:** `Multimodal Prior-Informed Flow Matching (cs.GR, cs.CV, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_prior_flow_residual_loss.py`](./verify_prior_flow_residual_loss.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0b63a84c23bfeeb5d44c68289b69de55f83f3b97a7d17c26bde87140b87fd20c`
- **Lean 4.36.0 Module:** [`lean/PriorFlowResidualLoss.lean`](./lean/PriorFlowResidualLoss.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies residual flow decomposition z_res + z_prior = z, zero-residual flow optimality, and VAE-alignment composite loss monotonicity.

- Verified 3 exact-Q residual flow trajectories confirming zero flow-matching MSE at velocity target z - z_prior - z_0
- Formalized 20 Init-only Lean 4.36.0 theorems including zRes_reconstruct, totalLoss_mono_losses, and fmSq_scale (ALL_ZERO_BAD)
