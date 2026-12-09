# Sweep #24204 — Linear Hadamard ill-posedness of the 3D free-boundary incompressible ideal MHD at a rotating equilibrium (`arXiv:2612.10248`, Cycle #2638)

- **Date:** 2026-12-09
- **Paper:** *Linear Hadamard ill-posedness of the 3D free-boundary incompressible ideal MHD at a rotating equilibrium*, `arXiv:2612.10248` (`Analysis of PDEs, Free-Boundary Ideal MHD (math.AP)`)
- **Contribution:** [#21873 — `contributions/2026-12-09_hadamard_free_mhd_rotating_instability/NOTE.md`](../contributions/2026-12-09_hadamard_free_mhd_rotating_instability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24109` | **Verifier SHA-256:** `76d1d00b5abe4638ee10706c2467615ed050938789adcab532c5507c4cf15c09`
- **Verification:** **CLEAN PASS** — `python -W error verify_hadamard_free_mhd_rotating_instability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HadamardFreeMhdRotatingInstability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Hadamard Re(t) sector nonnegativity, exact stationary MHD force balance residual (0,0,0), and boundary pressure vanishing checks
- Formalized 20 Init-only Lean 4.36.0 theorems including force_balance_exact, pressure_interior_strict_neg, and hadamard_ret_num_pos (ALL_ZERO_BAD)
