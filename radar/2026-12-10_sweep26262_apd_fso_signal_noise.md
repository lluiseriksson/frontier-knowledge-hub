# Sweep #26262 — Ergodic Rate Analysis of Aperture-Diversity APD FSO Links under Correlated Turbulence and Signal-Dependent Noise (`arXiv:2612.09530`, Cycle #2916)

- **Date:** 2026-12-10
- **Paper:** *Ergodic Rate Analysis of Aperture-Diversity APD FSO Links under Correlated Turbulence and Signal-Dependent Noise*, `arXiv:2612.09530` (`Optical Communications & Information Theory (cs.IT)`)
- **Contribution:** [#23681 — `contributions/2026-12-10_apd_fso_signal_noise/NOTE.md`](../contributions/2026-12-10_apd_fso_signal_noise/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26167` | **Verifier SHA-256:** `e7afe9ae0e8b1f6388f883023276c541ef487bcd7d38083c8574e6d9fb14b5a0`
- **Verification:** **CLEAN PASS** — `python -W error verify_apd_fso_rates.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true APDFSOSignalNoise.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering MRC vs EGC aperture-diversity SNR bounds, APD excess noise scaling F(M), and signal-dependent variance identities
- Formalized 20 Init-only Lean 4.36.0 theorems including mrc_bracket_denom_order, mrc_bracket_cleared_ineq, and mrc_bracket_gap_identity (ALL_ZERO_BAD)
