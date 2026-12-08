# Every Liter Has a ZIP Code: A Spatiotemporal Assessment of U.S. Data Center Water Consumption Across Subwatersheds (`arXiv:2612.11647`)

- **Cycle:** `#2083` | **Contrib:** `#18749` | **Sweep:** `#20535`
- **Opportunity ID:** `OPP-2026-12-08-20565`
- **Domain:** `Data Center Watershed Footprint Accounting (cs.CY)`
- **Python Verifier (`-W error`):** [`verify_datacenter_water_share_bounds.py`](./verify_datacenter_water_share_bounds.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=487eba31ba2519d79b2c54b0aac3ead2f7b9c26365307021750938943196525e`
- **Lean 4.36.0 Module:** [`lean/DatacenterWaterShareBounds.lean`](./lean/DatacenterWaterShareBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies subwatershed direct+grid water footprint share s = (W_on + e_DC E_DC)/(C_irr + C_ps + e_US G_US) in [0, 1] and WUE monotonicity.

- Verified 4 exact-Q watershed hydro-indirect and LBNL consumption share ratios in [0, 1] and strict dilution under baseline growth
- Formalized 20 Init-only Lean 4.36.0 theorems including dcNum_mono_power, basinDen_ge_irr, and dcNum_lbnl_match (ALL_ZERO_BAD)
