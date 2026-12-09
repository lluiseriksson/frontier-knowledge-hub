# Sweep #23675 — The thermodynamic limit of classical lattice dipoles in an applied field (`arXiv:2612.10503`, Cycle #2554)

- **Date:** 2026-12-09
- **Paper:** *The thermodynamic limit of classical lattice dipoles in an applied field*, `arXiv:2612.10503` (`Statistical Mechanics, Lattice Dipoles & Demagnetization Factors (math-ph, cond-mat.stat-mech)`)
- **Contribution:** [#21444 — `contributions/2026-12-09_lattice_dipole_demag/NOTE.md`](../contributions/2026-12-09_lattice_dipole_demag/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23580` | **Verifier SHA-256:** `46bb3b107d5063fe5646abd7c7910e3a85b13a21635b6da28d4e138032dbbf58`
- **Verification:** **CLEAN PASS** — `python -W error verify_lattice_dipole_demag.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LatticeDipoleDemag.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dipole tensor trace cancellation, triaxial ellipsoid demagnetization sum rule, and variational rate function nonnegativity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dipole_tensor_trace_zero, demag_shifted_trace_zero, and rate_function_nonneg (ALL_ZERO_BAD)
