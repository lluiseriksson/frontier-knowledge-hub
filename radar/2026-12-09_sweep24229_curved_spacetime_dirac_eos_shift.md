# Sweep #24229 — Does gravity modify the equation of state inside neutron stars? A local-observer calculation for Dirac fermions (`arXiv:2612.10188`, Cycle #2663)

- **Date:** 2026-12-09
- **Paper:** *Does gravity modify the equation of state inside neutron stars? A local-observer calculation for Dirac fermions*, `arXiv:2612.10188` (`High Energy & Nuclear Physics, Curved-Spacetime EoS (hep-ph, astro-ph.HE, gr-qc, hep-th, nucl-th)`)
- **Contribution:** [#21898 — `contributions/2026-12-09_curved_spacetime_dirac_eos_shift/NOTE.md`](../contributions/2026-12-09_curved_spacetime_dirac_eos_shift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24134` | **Verifier SHA-256:** `571711e33d5014fa2d47534594cb5cf47d34e608b62911fd1770938101a73a88`
- **Verification:** **CLEAN PASS** — `python -W error verify_curved_spacetime_dirac_eos_shift.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CurvedSpacetimeDiracEosShift.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q conformal coupling invariance (xi = 1/6), Painleve-Gullstrand Pythagorean boost (3/5, 4/5 -> gamma = 5/3), and Euler thermodynamic checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conformal_p1_vanishes, conformal_p2_vanishes, and pg_lorentz_boost_identity (ALL_ZERO_BAD)
