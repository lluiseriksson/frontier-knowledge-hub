# RAGOR-CT: Learning Where and How to Retrieve Organ-Specific Evidence via Reinforcement Learning for 3D CT Radiology Report Generation (`arXiv:2612.08414`)

- **Cycle:** `#3323` | **Contrib:** `#25908` | **Sweep:** `#28894`
- **Opportunity ID:** `OPP-2026-12-10-28799`
- **Domain:** `Computer Vision / Computation and Language (cs.CV; cs.CL)`
- **Python Verifier (`-W error`):** [`verify_ragor_ct_organ_evidence.py`](./verify_ragor_ct_organ_evidence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c9695935df1f109c5e73ed5deb8ad67818a89b9bcbbf38edad0885970ad5074e`
- **Lean 4.36.0 Module:** [`RagorCtOrganEvidence.lean`](./RagorCtOrganEvidence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies organ dual-modal squared cosine similarity bounds 49/60 and 64/81 in [0, 1] (eq:dual_modal_similarity), reranker MSE 1/100 with unique top-1 evidence selection (eq:reranker_loss), and 5-way state concatenation dim 416.

- Verified 3 exact-Q medical-vision RL suites confirming Cauchy-Schwarz cosine bounds, reranker MSE minimization 1/100, and router dimension conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_two_dim, mse_loss_nonneg, and router_dim_concat (ALL_ZERO_BAD)
