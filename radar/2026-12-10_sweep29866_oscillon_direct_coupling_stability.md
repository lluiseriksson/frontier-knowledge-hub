# Sweep #29866 — On the Stability of Oscillons in the Presence of Direct Couplings (`arXiv:2612.15438`, Cycle #3405)

- **Date:** 2026-12-10
- **Paper:** *On the Stability of Oscillons in the Presence of Direct Couplings*, `arXiv:2612.15438` (`Cosmology and Nongalactic Astrophysics (astro-ph.CO)`)
- **Contribution:** [#26775 — `contributions/2026-12-10_oscillon_direct_coupling_stability/NOTE.md`](../contributions/2026-12-10_oscillon_direct_coupling_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29771` | **Verifier SHA-256:** `05dad1d7795a6c9b1ca6711d8082d0bc1a8d9eb9375680f75e9b2341c8cc0425`
- **Verification:** **CLEAN PASS** — `python -W error verify_oscillon_direct_coupling_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OscillonDirectCouplingStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q inflationary-lattice suites confirming f_n monotonicity across thresholds, E-model + portal nonnegativity, and exact 2x physical-to-comoving resolution doubling
- Formalized 20 Init-only Lean 4.36.0 theorems including portal_coupling_nonneg, oscillon_fraction_threshold_monotone, and halving_lattice_doubles_resolution (ALL_ZERO_BAD)
