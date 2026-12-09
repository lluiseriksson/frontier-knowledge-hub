# Sweep #21632 — A wideband pulse-broadening--dispersion-measure relation for 39 southern pulsars from 704 to 4032 MHz (`arXiv:2612.11090`, Cycle #2290)

- **Date:** 2026-12-09
- **Paper:** *A wideband pulse-broadening--dispersion-measure relation for 39 southern pulsars from 704 to 4032 MHz*, `arXiv:2612.11090` (`Wideband Pulsar Timing & Dispersion Measure (astro-ph.HE, astro-ph.GA)`)
- **Contribution:** [#19636 — `contributions/2026-12-09_pulsar_dispersion_delay_law/NOTE.md`](../contributions/2026-12-09_pulsar_dispersion_delay_law/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21662` | **Verifier SHA-256:** `97cefce06aa87cfa8aca406e47d86992fbe130b46c4adbce99ba71d4d591d19a`
- **Verification:** **CLEAN PASS** — `python -W error verify_pulsar_dispersion_delay_law.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PulsarDispersionDelayLaw.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q wideband pulsar dispersion delay telescoping identities across 704-4032 MHz
- Formalized 20 Init-only Lean 4.36.0 theorems including dispNum_factored, dispAdd_telescope, and dispNum_diff_sq_gap (ALL_ZERO_BAD)
