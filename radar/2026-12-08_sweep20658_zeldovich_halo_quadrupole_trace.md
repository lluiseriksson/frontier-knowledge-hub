# Sweep #20658 — Gravitational waves from the nonspherical collapse of halos in the LambdaCDM Universe (`arXiv:2612.11263`, Cycle #2206)

- **Date:** 2026-12-08
- **Paper:** *Gravitational waves from the nonspherical collapse of halos in the LambdaCDM Universe*, `arXiv:2612.11263` (`Cosmological Halo Collapse & Gravitational Waves (astro-ph.CO)`)
- **Contribution:** [#18872 — `contributions/2026-12-08_zeldovich_halo_quadrupole_trace/NOTE.md`](../contributions/2026-12-08_zeldovich_halo_quadrupole_trace/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20688` | **Verifier SHA-256:** `b47e7c3c01b42dd1fdbe9efe0371851af41ba7a6e2b4281e4ba8976078718eb1`
- **Verification:** **CLEAN PASS** — `python -W error verify_zeldovich_halo_quadrupole_trace.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ZeldovichHaloQuadrupoleTrace.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Zel'dovich collapse geometries confirming exact quadrupole trace vanishing and diagonal isotropy cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including qTraceScaled_zero, qDiagScaled_isotropic, and gwPowDen_nonneg (ALL_ZERO_BAD)
