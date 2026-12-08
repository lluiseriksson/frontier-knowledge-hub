# Cycle #2083 — Data Center Direct & Grid-Indirect Watershed Share Bounds (`arXiv:2612.11647`)

- **Paper:** Yuelin Han, Zhifeng Wu, Adam Wierman, Shaolei Ren, *Every Liter Has a ZIP Code: A Spatiotemporal Assessment of U.S. Data Center Water Consumption Across Subwatersheds*, [`arXiv:2612.11647`](https://arxiv.org/abs/2612.11647) (`cs.CY`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_datacenter_water_share_bounds.py`](./verify_datacenter_water_share_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DatacenterWaterShareBounds.lean`](./lean/DatacenterWaterShareBounds.lean)

## Verified Core Results
1. **LBNL & Hydro-Indirect Watershed Share Bounds (`eq:lbnl_share`, `eq:hydro_share`):** Exact rational verification that watershed footprint fraction `s = (W_on + e_DC E_DC) / (C_irr + C_ps + e_US G_US)` obeys `[0, 1]` enclosure whenever `W_on + e_DC E_DC <= Total` and exact monotonicity wrt direct cooling water `W_on` and power usage `E_DC`.
