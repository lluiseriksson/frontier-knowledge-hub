# Sweep #21642 — Cross-model Refusal Transfer (`arXiv:2612.11053`, Cycle #2300)

- **Date:** 2026-12-09
- **Paper:** *Cross-model Refusal Transfer*, `arXiv:2612.11053` (`Cross-Model Refusal Steering & Orthogonal Subspaces (cs.AI, cs.CL)`)
- **Contribution:** [#19646 — `contributions/2026-12-09_refusal_ortho_proj_transfer/NOTE.md`](../contributions/2026-12-09_refusal_ortho_proj_transfer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21672` | **Verifier SHA-256:** `dbe8ccfbe498602bf3b359dcc8a538811c668884ff2821e8cbe1acc0c30ba837`
- **Verification:** **CLEAN PASS** — `python -W error verify_refusal_ortho_proj_transfer.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RefusalOrthoProjTransfer.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gram-Schmidt refusal vector orthogonal projections and Pythagorean norm splits
- Formalized 20 Init-only Lean 4.36.0 theorems including projResX_eq_cross, projRes_ortho_r, and projRes_norm_eq (ALL_ZERO_BAD)
