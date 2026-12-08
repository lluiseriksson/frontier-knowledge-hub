# PILOT: Physically-Informed Line identificatiOn Tool. A physically motivated classifier for metal lines in quasar spectra (`arXiv:2612.11632`)

- **Cycle:** `#2079` | **Contrib:** `#18745` | **Sweep:** `#20531`
- **Opportunity ID:** `OPP-2026-12-08-20561`
- **Domain:** `Quasar Absorption Spectroscopy & Line Identification (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_pilot_quasar_line_snr_centroid.py`](./verify_pilot_quasar_line_snr_centroid.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5377b22f9a1ad9c0cf00aeb0586589770ef6ee28e6c197f8ce36190bb88f3560`
- **Lean 4.36.0 Module:** [`lean/PilotQuasarLineSnrCentroid.lean`](./lean/PilotQuasarLineSnrCentroid.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies equivalent width W_r = Delta_lam sum(1-f_i) positivity, continuum zeros, and flux-deficit wavelength centroid enclosure in [lambda_min, lambda_max].

- Verified 3 exact-Q spectral absorption profiles checking W_r, centroid wavelength bracket [lam_min, lam_max], and SNR^2
- Formalized 20 Init-only Lean 4.36.0 theorems including centroidNum2_lower, centroidNum2_upper, and centroidNum2_shift (ALL_ZERO_BAD)
