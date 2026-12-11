# Sweep #30943 — The frequency-dependent energy distribution of FRB 20240114A as revealed by the Nançay Radio Telescope (`arXiv:2612.17135`, Cycle #3592)

- **Date:** 2026-12-11
- **Paper:** *The frequency-dependent energy distribution of FRB 20240114A as revealed by the Nançay Radio Telescope*, `arXiv:2612.17135` (`High Energy Astrophysical Phenomena (astro-ph.HE)`)
- **Contribution:** [#27707 — `contributions/2026-12-11_frb20240114a_frequency_energy/NOTE.md`](../contributions/2026-12-11_frb20240114a_frequency_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30403` | **Verifier SHA-256:** `6c2922804e834fa9a36fecf40a552df5603b8344db6b29c3ea9989085eab1ab4`
- **Verification:** **CLEAN PASS** — `python -W error verify_frb20240114a_frequency_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Frb20240114aFrequencyEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q FRB-energetics suites confirming 817-burst census, energy-integral exponent sign flip across gamma = -1, and 1.94e30 erg/Hz crossover
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_integrand_sign_flip, nancay_total_burst_count, and burst_rate_lo_exceeds_hi (ALL_ZERO_BAD)
