# Sweep #27756 — Link Modeling and Measurements for Open-Source O-RAN Standalone Private Networks (`arXiv:2612.09094`, Cycle #3075)

- **Date:** 2026-12-10
- **Paper:** *Link Modeling and Measurements for Open-Source O-RAN Standalone Private Networks*, `arXiv:2612.09094` (`Signal Processing & O-RAN Wireless Networks (eess.SP)`)
- **Contribution:** [#24965 — `contributions/2026-12-10_oran_link_model/NOTE.md`](../contributions/2026-12-10_oran_link_model/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27661` | **Verifier SHA-256:** `50315bf3ea3fc6ad6f096eb66bb5f84aa52069063742472987d0a8be4329eb05`
- **Verification:** **CLEAN PASS** — `python -W error verify_oran_link_model.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ORANLinkModel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q O-RAN PHY/MAC suites confirming transport-block retransmission ratios, impaired SINR decomposition, unit mean PAPR, and error-floor bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ibler_beta_cleared_identity, tx_power_delta_add, and sinr_reciprocal_additive_bound (ALL_ZERO_BAD)
