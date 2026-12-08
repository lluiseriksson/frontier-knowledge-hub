# Sweep #20535 — Every Liter Has a ZIP Code: A Spatiotemporal Assessment of U.S. Data Center Water Consumption Across Subwatersheds (`arXiv:2612.11647`, Cycle #2083)

- **Date:** 2026-12-08
- **Paper:** *Every Liter Has a ZIP Code: A Spatiotemporal Assessment of U.S. Data Center Water Consumption Across Subwatersheds*, `arXiv:2612.11647` (`Data Center Watershed Footprint Accounting (cs.CY)`)
- **Contribution:** [#18749 — `contributions/2026-12-08_datacenter_water_share_bounds/NOTE.md`](../contributions/2026-12-08_datacenter_water_share_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20565` | **Verifier SHA-256:** `487eba31ba2519d79b2c54b0aac3ead2f7b9c26365307021750938943196525e`
- **Verification:** **CLEAN PASS** — `python -W error verify_datacenter_water_share_bounds.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DatacenterWaterShareBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q watershed hydro-indirect and LBNL consumption share ratios in [0, 1] and strict dilution under baseline growth
- Formalized 20 Init-only Lean 4.36.0 theorems including dcNum_mono_power, basinDen_ge_irr, and dcNum_lbnl_match (ALL_ZERO_BAD)
