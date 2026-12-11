# The Circumbinary Disk of HD 34700A: III. Methanol and formaldehyde line detections (`arXiv:2612.17295`)

- **Cycle:** `#3489` | **Contrib:** `#27244` | **Sweep:** `#30395`
- **Opportunity ID:** `OPP-2026-12-11-30300`
- **Domain:** `Earth and Planetary Astrophysics (astro-ph.EP); Astrophysics of Galaxies (astro-ph.GA); Solar and Stellar Astrophysics (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_hd34700a_methanol_formaldehyde.py`](./verify_hd34700a_methanol_formaldehyde.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1ec2a196a131ca295a2672ae4a67fcf881764705133e70ff0fdeac886cdad16e`
- **Lean 4.36.0 Module:** [`Hd34700aMethanolFormaldehyde.lean`](./Hd34700aMethanolFormaldehyde.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 1 CH3OH + 3 p-H2CO + 2 = 6 ALMA Band 6 detections, H2CO column density log N_T = 13.6 +/- 0.2 ([67/5, 69/5]) at T_rot ~ 100 K, and CH3OH/H2CO abundance ratio 4.9^{+1.8}_{-1.3} remaining strictly above unity ([18/5, 67/10]) with N_T/Q cancellation.

- Verified 3 exact-Q astrochemistry suites confirming 6-line count & [13.4, 13.8] log column density, above-unity [3.6, 6.7] methanol/formaldehyde ratio, and LTE ratio cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including abundance_ratio_above_unity_lower, h2co_log_nt_in_13_to_14, and opt_thin_ratio_cancels_nt (ALL_ZERO_BAD)
