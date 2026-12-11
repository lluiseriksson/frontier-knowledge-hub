# The frequency-dependent energy distribution of FRB 20240114A as revealed by the Nançay Radio Telescope (`arXiv:2612.17135`)

- **Cycle:** `#3592` | **Contrib:** `#27707` | **Sweep:** `#30943`
- **Opportunity ID:** `OPP-2026-12-11-30403`
- **Domain:** `High Energy Astrophysical Phenomena (astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_frb20240114a_frequency_energy.py`](./verify_frb20240114a_frequency_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6c2922804e834fa9a36fecf40a552df5603b8344db6b29c3ea9989085eab1ab4`
- **Lean 4.36.0 Module:** [`Frb20240114aFrequencyEnergy.lean`](./Frb20240114aFrequencyEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ECLAT Nancay radio monitoring of FRB 20240114A across 102h / 817 bursts (762 at 1.2-1.7 GHz + 55 at 2.2-2.8 GHz): critical spectral flattening gamma = -1.43 -> -0.94 crossing gamma = -1 (flipping gamma + 1 from -43/100 to +6/100) and DM drift +7/2370 pc/cm^3/day.

- Verified 3 exact-Q FRB-energetics suites confirming 817-burst census, energy-integral exponent sign flip across gamma = -1, and 1.94e30 erg/Hz crossover
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_integrand_sign_flip, nancay_total_burst_count, and burst_rate_lo_exceeds_hi (ALL_ZERO_BAD)
