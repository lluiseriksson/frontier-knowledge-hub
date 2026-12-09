# Does gravity modify the equation of state inside neutron stars? A local-observer calculation for Dirac fermions (`arXiv:2612.10188`)

- **Cycle:** `#2663` | **Contrib:** `#21898` | **Sweep:** `#24229`
- **Opportunity ID:** `OPP-2026-12-09-24134`
- **Domain:** `High Energy & Nuclear Physics, Curved-Spacetime EoS (hep-ph, astro-ph.HE, gr-qc, hep-th, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_curved_spacetime_dirac_eos_shift.py`](./verify_curved_spacetime_dirac_eos_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=571711e33d5014fa2d47534594cb5cf47d34e608b62911fd1770938101a73a88`
- **Lean 4.36.0 Module:** [`lean/CurvedSpacetimeDiracEosShift.lean`](./lean/CurvedSpacetimeDiracEosShift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conformal coupling decoupling P_1 = P_2 = 0 at xi = 1/6, Painleve-Gullstrand lapse N^2 = e^nu + Phi^2, and Lorentz factor gamma^2*(1-v^2)=1.

- Verified 3 exact-Q conformal coupling invariance (xi = 1/6), Painleve-Gullstrand Pythagorean boost (3/5, 4/5 -> gamma = 5/3), and Euler thermodynamic checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conformal_p1_vanishes, conformal_p2_vanishes, and pg_lorentz_boost_identity (ALL_ZERO_BAD)
