# Sweep #22671 — Ballistic energy transport in lattice model with NP symmetric cubic and quartic nonlinearities (`arXiv:2612.10759`, Cycle #2439)

- **Date:** 2026-12-09
- **Paper:** *Ballistic energy transport in lattice model with NP symmetric cubic and quartic nonlinearities*, `arXiv:2612.10759` (`NP-Symmetric Ballistic Lattice Nonlinearities (physics.class-ph, nlin.CD)`)
- **Contribution:** [#20565 — `contributions/2026-12-09_np_lattice_ballistic_energy/NOTE.md`](../contributions/2026-12-09_np_lattice_ballistic_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22261` | **Verifier SHA-256:** `774ad7d91c0b58c2cc7b32d6f0a7a31a8042aebf5e3fb22c19ace6de4a620e9d`
- **Verification:** **CLEAN PASS** — `python -W error verify_np_lattice_ballistic_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NpLatticeBallisticEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quadratic Hamiltonian translation/parity invariance, odd-mode selector, and cubic parity flip checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ham2_translation_invariant, ham2_parity, and np_diff_cubic_parity (ALL_ZERO_BAD)
