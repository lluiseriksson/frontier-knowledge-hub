# Ergodic Rate Analysis of Aperture-Diversity APD FSO Links under Correlated Turbulence and Signal-Dependent Noise (`arXiv:2612.09530`)

- **Cycle:** `#2916` | **Contrib:** `#23681` | **Sweep:** `#26262`
- **Opportunity ID:** `OPP-2026-12-10-26167`
- **Domain:** `Optical Communications & Information Theory (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_apd_fso_rates.py`](./verify_apd_fso_rates.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e7afe9ae0e8b1f6388f883023276c541ef487bcd7d38083c8574e6d9fb14b5a0`
- **Lean 4.36.0 Module:** [`APDFSOSignalNoise.lean`](./APDFSOSignalNoise.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rational Jensen-gap ergodic capacity comparisons, aperture-diversity SNR combining brackets (N >= 1), and APD excess noise factor positivity bounds over Q.

- Verified 3 exact-Q suites covering MRC vs EGC aperture-diversity SNR bounds, APD excess noise scaling F(M), and signal-dependent variance identities
- Formalized 20 Init-only Lean 4.36.0 theorems including mrc_bracket_denom_order, mrc_bracket_cleared_ineq, and mrc_bracket_gap_identity (ALL_ZERO_BAD)
