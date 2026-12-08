# DRL for Joint UAV Trajectory, Active RIS Configuration, and Power Control in CoMP Networks (`arXiv:2612.11640`)

- **Cycle:** `#2081` | **Contrib:** `#18747` | **Sweep:** `#20533`
- **Opportunity ID:** `OPP-2026-12-08-20563`
- **Domain:** `CoMP-NOMA UAV Communications & SIC Power Ordering (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_comp_noma_uav_sic_bounds.py`](./verify_comp_noma_uav_sic_bounds.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=59787131f5bc29db3da0dea70d8f954a0821fb7480bf378a295c500adfce1fa7`
- **Lean 4.36.0 Module:** [`lean/CompNomaUavSicBounds.lean`](./lean/CompNomaUavSicBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sufficient NOMA SIC decoding power floor p_1 >= Gamma_th(|h_1|^2 p_2 + sigma^2)/|h_1|^2 and UAV altitude-box / velocity constraints.

- Verified 4 exact-Q NOMA two-user SIC decoding thresholds, post-SIC weak/strong user SINRs, and 3D UAV step speed / altitude box constraints
- Formalized 20 Init-only Lean 4.36.0 theorems including clampAlt_in_box, sicMargin_nonneg_iff, and sicMargin_anti_p2 (ALL_ZERO_BAD)
