# Link Modeling and Measurements for Open-Source O-RAN Standalone Private Networks (`arXiv:2612.09094`)

- **Cycle:** `#3075` | **Contrib:** `#24965` | **Sweep:** `#27756`
- **Opportunity ID:** `OPP-2026-12-10-27661`
- **Domain:** `Signal Processing & O-RAN Wireless Networks (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_oran_link_model.py`](./verify_oran_link_model.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=50315bf3ea3fc6ad6f096eb66bb5f84aa52069063742472987d0a8be4329eb05`
- **Lean 4.36.0 Module:** [`ORANLinkModel.lean`](./ORANLinkModel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies slot accounting iBLER = F/(O-F) and beta = iBLER/(1+iBLER) thm:slots/eq:ibler, reciprocal SINR additivity eq:sinr, PAPR mean normalization eq:psi, and tx power delta eq:ptx.

- Verified 3 exact-Q O-RAN PHY/MAC suites confirming transport-block retransmission ratios, impaired SINR decomposition, unit mean PAPR, and error-floor bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ibler_beta_cleared_identity, tx_power_delta_add, and sinr_reciprocal_additive_bound (ALL_ZERO_BAD)
