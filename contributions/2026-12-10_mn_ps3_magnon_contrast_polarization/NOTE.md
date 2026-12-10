# Magnon lifetime contrast and the reversal of thermal electric polarization in a model of MnPS_3 (`arXiv:2612.08315`)

- **Cycle:** `#3348` | **Contrib:** `#25933` | **Sweep:** `#28919`
- **Opportunity ID:** `OPP-2026-12-10-28824`
- **Domain:** `Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_mn_ps3_magnon_contrast_polarization.py`](./verify_mn_ps3_magnon_contrast_polarization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=866523acc6009f45dcfd4ba280d4299b30c7490055e6c4bc3f5d1243158316a9`
- **Lean 4.36.0 Module:** [`MnPs3MagnonContrastPolarization.lean`](./MnPs3MagnonContrastPolarization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact magnon contrast reversal threshold R = 5/2 with Q_theta in [-1, 1] switching sign across R_opt (eq:crit, eq:map_balance), odd anisotropy splitting K^{odd} = 3/4 (eq:odd), and honeycomb lattice sublattice balance.

- Verified 3 exact-Q condensed-matter suites confirming exact sign reversal at contrast R=5/2, odd anisotropy extraction 3/4, and honeycomb vector closure
- Formalized 20 Init-only Lean 4.36.0 theorems including reversal_threshold_sign, odd_even_part_recover, and sublattice_anisotropy_diff (ALL_ZERO_BAD)
