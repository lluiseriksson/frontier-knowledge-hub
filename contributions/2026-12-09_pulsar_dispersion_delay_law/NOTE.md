# A wideband pulse-broadening--dispersion-measure relation for 39 southern pulsars from 704 to 4032 MHz (`arXiv:2612.11090`)

- **Cycle:** `#2290` | **Contrib:** `#19636` | **Sweep:** `#21632`
- **Opportunity ID:** `OPP-2026-12-09-21662`
- **Domain:** `Wideband Pulsar Timing & Dispersion Measure (astro-ph.HE, astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_pulsar_dispersion_delay_law.py`](./verify_pulsar_dispersion_delay_law.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=97cefce06aa87cfa8aca406e47d86992fbe130b46c4adbce99ba71d4d591d19a`
- **Lean 4.36.0 Module:** [`lean/PulsarDispersionDelayLaw.lean`](./lean/PulsarDispersionDelayLaw.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies wideband dispersion delay numerator factorization ref^2 - nu^2 = (ref - nu)*(ref + nu), exact two-band telescoping dispAdd, and doubling/tripling delay ratios.

- Verified 3 exact-Q wideband pulsar dispersion delay telescoping identities across 704-4032 MHz
- Formalized 20 Init-only Lean 4.36.0 theorems including dispNum_factored, dispAdd_telescope, and dispNum_diff_sq_gap (ALL_ZERO_BAD)
