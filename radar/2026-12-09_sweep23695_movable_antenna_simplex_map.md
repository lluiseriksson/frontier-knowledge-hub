# Sweep #23695 — A Unified Framework for Efficient Movable Antenna Position Optimization (`arXiv:2612.10439`, Cycle #2574)

- **Date:** 2026-12-09
- **Paper:** *A Unified Framework for Efficient Movable Antenna Position Optimization*, `arXiv:2612.10439` (`Signal Processing, Movable Antenna Arrays & Ordered Simplex Bijection (eess.SP, cs.IT)`)
- **Contribution:** [#21464 — `contributions/2026-12-09_movable_antenna_simplex_map/NOTE.md`](../contributions/2026-12-09_movable_antenna_simplex_map/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23600` | **Verifier SHA-256:** `9c2469d411af1ea752813845a8f47bfbef1e5602ca1f20ac1084332a86259418`
- **Verification:** **CLEAN PASS** — `python -W error verify_movable_antenna_simplex_map.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MovableAntennaSimplexMap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q simplex bijection preservation, antenna spacing telescoping, and unit-path modulus envelope checks
- Formalized 20 Init-only Lean 4.36.0 theorems including telescope_three_antennas, spacing_to_ordered_slack, and upper_aperture_feasible (ALL_ZERO_BAD)
