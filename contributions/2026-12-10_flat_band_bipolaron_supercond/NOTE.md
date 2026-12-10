# Bipolarons and superconductivity in flat bands (`arXiv:2612.08308`)

- **Cycle:** `#3350` | **Contrib:** `#25935` | **Sweep:** `#28921`
- **Opportunity ID:** `OPP-2026-12-10-28826`
- **Domain:** `Superconductivity (cond-mat.supr-con)`
- **Python Verifier (`-W error`):** [`verify_flat_band_bipolaron_supercond.py`](./verify_flat_band_bipolaron_supercond.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=47223e5acdb46576c387362e3d72e61948c60c3d3326fbc1708134721ead828a`
- **Lean 4.36.0 Module:** [`FlatBandBipolaronSupercond.lean`](./FlatBandBipolaronSupercond.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tight-binding bipolaron binding energy gap -4*q < -2*q and inverse effective mass positivity, uniform Wannier metric norm lower bound 16 + 4*e^2 >= 16, and strong-coupling Holstein pair hopping balance.

- Verified 3 exact-Q flat-band bipolaron suites confirming exact binding gap, Wannier overlap metric norm bounds, and pair-hopping mass scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including bipolaron_integer_gap, wannier_norm_ge_one, and pair_hopping_bound (ALL_ZERO_BAD)
