# Sweep #25238 — Conservation laws for stationary harmonic maps into closed manifolds and applications (`arXiv:2612.09906`, Cycle #2782)

- **Date:** 2026-12-09
- **Paper:** *Conservation laws for stationary harmonic maps into closed manifolds and applications*, `arXiv:2612.09906` (`Geometric PDEs & Calculus of Variations, Stationary Harmonic Maps (math.AP, math.DG)`)
- **Contribution:** [#22802 — `contributions/2026-12-09_stationary_harmonic_maps_conservation/NOTE.md`](../contributions/2026-12-09_stationary_harmonic_maps_conservation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25143` | **Verifier SHA-256:** `150600664c4a14b09fe63b292933317f0e766d1aab5b7c0684233cd22d600244`
- **Verification:** **CLEAN PASS** — `python -W error verify_harmonic_conservation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HarmonicMapConservation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Shatah S^2 frame reconstruction sum_a u^a J^{ab} = p^b, 4x4 discrete curl-grad cancellation (residual=0), and harmonic tension multiplier 17/4
- Formalized 20 Init-only Lean 4.36.0 theorems including shatahRecon3_exact, shatahRecon3_on_unit_tangent, and jacobianDet2_antisymm_rows (ALL_ZERO_BAD)
