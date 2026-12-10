# Sweep #28351 — ADAPT: Adaptive Discrepancy Alignment for Pretraining-Free Test-Time Low-Dose CT Restoration (`arXiv:2612.08723`, Cycle #3225)

- **Date:** 2026-12-10
- **Paper:** *ADAPT: Adaptive Discrepancy Alignment for Pretraining-Free Test-Time Low-Dose CT Restoration*, `arXiv:2612.08723` (`Computer Vision / Machine Learning (cs.CV; cs.LG)`)
- **Contribution:** [#25480 — `contributions/2026-12-10_adapt_lowdose_ct/NOTE.md`](../contributions/2026-12-10_adapt_lowdose_ct/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28256` | **Verifier SHA-256:** `55a3ba31aa838b83354090fc88ad45f438a50646ad5b2ec2587d89ab6713fa61`
- **Verification:** **CLEAN PASS** — `python -W error verify_adapt_lowdose_ct.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdaptLowdoseCt.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q test-time CT restoration suites confirming bidirectional consistency loss, aligned warp residual E_k = 3/16, and inverse displacement R_disc = 0
- Formalized 20 Init-only Lean 4.36.0 theorems including weighted_restoration_nonneg, bidirectional_loss_nonneg, and inverse_deformation_cancel (ALL_ZERO_BAD)
