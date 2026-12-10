# ADAPT: Adaptive Discrepancy Alignment for Pretraining-Free Test-Time Low-Dose CT Restoration (`arXiv:2612.08723`)

- **Cycle:** `#3225` | **Contrib:** `#25480` | **Sweep:** `#28351`
- **Opportunity ID:** `OPP-2026-12-10-28256`
- **Domain:** `Computer Vision / Machine Learning (cs.CV; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_adapt_lowdose_ct.py`](./verify_adapt_lowdose_ct.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=55a3ba31aa838b83354090fc88ad45f438a50646ad5b2ec2587d89ab6713fa61`
- **Lean 4.36.0 Module:** [`AdaptLowdoseCt.lean`](./AdaptLowdoseCt.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bi-directional warped discrepancy mask loss eq:rest, motion-aligned CT observation residual E_k = 3/16 eq:obs/eq:full_energy, and inverse-consistent displacement cancellation eq:disc.

- Verified 3 exact-Q test-time CT restoration suites confirming bidirectional consistency loss, aligned warp residual E_k = 3/16, and inverse displacement R_disc = 0
- Formalized 20 Init-only Lean 4.36.0 theorems including weighted_restoration_nonneg, bidirectional_loss_nonneg, and inverse_deformation_cancel (ALL_ZERO_BAD)
