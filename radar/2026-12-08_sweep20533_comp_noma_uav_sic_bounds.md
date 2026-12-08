# Sweep #20533 — DRL for Joint UAV Trajectory, Active RIS Configuration, and Power Control in CoMP Networks (`arXiv:2612.11640`, Cycle #2081)

- **Date:** 2026-12-08
- **Paper:** *DRL for Joint UAV Trajectory, Active RIS Configuration, and Power Control in CoMP Networks*, `arXiv:2612.11640` (`CoMP-NOMA UAV Communications & SIC Power Ordering (eess.SP)`)
- **Contribution:** [#18747 — `contributions/2026-12-08_comp_noma_uav_sic_bounds/NOTE.md`](../contributions/2026-12-08_comp_noma_uav_sic_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20563` | **Verifier SHA-256:** `59787131f5bc29db3da0dea70d8f954a0821fb7480bf378a295c500adfce1fa7`
- **Verification:** **CLEAN PASS** — `python -W error verify_comp_noma_uav_sic_bounds.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CompNomaUavSicBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q NOMA two-user SIC decoding thresholds, post-SIC weak/strong user SINRs, and 3D UAV step speed / altitude box constraints
- Formalized 20 Init-only Lean 4.36.0 theorems including clampAlt_in_box, sicMargin_nonneg_iff, and sicMargin_anti_p2 (ALL_ZERO_BAD)
