# Sweep #19939 — The Yukawa--Hartree problem at fixed mass: sharp binding threshold, uniqueness of ground states, and comparison principle (`arXiv:2612.10957`, Cycle #1932)

- **Date:** 2026-12-08
- **Paper:** *The Yukawa--Hartree problem at fixed mass: sharp binding threshold, uniqueness of ground states, and comparison principle*, `arXiv:2612.10957` (`Nonlinear Dispersive PDEs & Quantum Physics (math.AP)`)
- **Contribution:** [#18443 — `contributions/2026-12-08_yukawa_hartree_binding_threshold/NOTE.md`](../contributions/2026-12-08_yukawa_hartree_binding_threshold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19969` | **Verifier SHA-256:** `87da319ae2ecbc44175c8184fc3926f1659a531fccbf9041ef2d4899c4c45173`
- **Verification:** **CLEAN PASS** — `python -W error verify_yukawa_hartree_binding_threshold.py` -> `CHECKS=162`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true YukawaHartreeBindingThreshold.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 162 exact-Q virial non-binding margins, strict Lagrange frequency floors above N_c, and screened operator comparison signs
- Formalized 20 Init-only Lean 4.36.0 theorems covering sharp_energy_nonneg, omega_strict_excess, and yukawa_operator_factor_expand (ALL_ZERO_BAD)
