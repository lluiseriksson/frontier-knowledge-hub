# Sweep #28894 — RAGOR-CT: Learning Where and How to Retrieve Organ-Specific Evidence via Reinforcement Learning for 3D CT Radiology Report Generation (`arXiv:2612.08414`, Cycle #3323)

- **Date:** 2026-12-10
- **Paper:** *RAGOR-CT: Learning Where and How to Retrieve Organ-Specific Evidence via Reinforcement Learning for 3D CT Radiology Report Generation*, `arXiv:2612.08414` (`Computer Vision / Computation and Language (cs.CV; cs.CL)`)
- **Contribution:** [#25908 — `contributions/2026-12-10_ragor_ct_organ_evidence/NOTE.md`](../contributions/2026-12-10_ragor_ct_organ_evidence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28799` | **Verifier SHA-256:** `c9695935df1f109c5e73ed5deb8ad67818a89b9bcbbf38edad0885970ad5074e`
- **Verification:** **CLEAN PASS** — `python -W error verify_ragor_ct_organ_evidence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RagorCtOrganEvidence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q medical-vision RL suites confirming Cauchy-Schwarz cosine bounds, reranker MSE minimization 1/100, and router dimension conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_two_dim, mse_loss_nonneg, and router_dim_concat (ALL_ZERO_BAD)
