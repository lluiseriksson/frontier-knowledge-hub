# Gaia BH15: an ancient, massive, proto-Milky Way black hole (`arXiv:2612.11680`)

- **Cycle:** `#2096` | **Contrib:** `#18762` | **Sweep:** `#20548`
- **Opportunity ID:** `OPP-2026-12-08-20578`
- **Domain:** `Milky Way Abundance Archaeology & Black Hole Hosts (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_gaia_bh15_metallicity_separator.py`](./verify_gaia_bh15_metallicity_separator.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=cdd5e5ef3d0e0361a55ee0f4fc838099f22a91aa787556297832b55445198af2`
- **Lean 4.36.0 Module:** [`lean/GaiaBh15MetallicitySeparator.lean`](./lean/GaiaBh15MetallicitySeparator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies piecewise-linear [alpha/Fe]-[M/H] metallicity separator ramp s in [0.05, 0.15] monotonicity and exact plateau/knot transitions.

- Verified 8 exact-Q [M/H] grid checkpoints confirming monotonically non-increasing separator bounds [0.05, 0.15]
- Formalized 20 Init-only Lean 4.36.0 theorems including sepExact_ge_floor, sepExact_anti, and sepExact_mid_strict (ALL_ZERO_BAD)
