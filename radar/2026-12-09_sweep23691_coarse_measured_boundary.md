# Sweep #23691 — Boundary criterion in measured coarse geometry (`arXiv:2612.10451`, Cycle #2570)

- **Date:** 2026-12-09
- **Paper:** *Boundary criterion in measured coarse geometry*, `arXiv:2612.10451` (`Metric Geometry, Coarse Amenability & Isoperimetric Boundaries (math.MG)`)
- **Contribution:** [#21460 — `contributions/2026-12-09_coarse_measured_boundary/NOTE.md`](../contributions/2026-12-09_coarse_measured_boundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23596` | **Verifier SHA-256:** `4102b0dbe4141f2f52fb687961863ece53934ec411f7a21a6b31c861c05e434f`
- **Verification:** **CLEAN PASS** — `python -W error verify_coarse_measured_boundary.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoarseMeasuredBoundary.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q simplicial boundary d^2=0 cancellation, coarse Harnack ratio, and product measure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including simplicial_dd_zero, harnack_slack_nonneg, and coarse_iso_gap_nonneg (ALL_ZERO_BAD)
