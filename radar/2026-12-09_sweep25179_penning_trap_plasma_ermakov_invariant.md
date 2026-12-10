# Sweep #25179 — Large amplitude oscillations and invariants for collisional cold electron-neutral plasma in a time-dependent harmonic Penning-Malmberg trap (`arXiv:2612.10034`, Cycle #2723)

- **Date:** 2026-12-09
- **Paper:** *Large amplitude oscillations and invariants for collisional cold electron-neutral plasma in a time-dependent harmonic Penning-Malmberg trap*, `arXiv:2612.10034` (`Plasma & Mathematical Physics, Penning-Malmberg Ermakov Invariant (physics.plasm-ph, math-ph)`)
- **Contribution:** [#22743 — `contributions/2026-12-09_penning_trap_plasma_ermakov_invariant/NOTE.md`](../contributions/2026-12-09_penning_trap_plasma_ermakov_invariant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25084` | **Verifier SHA-256:** `965871090399fa726dab88ac857a722e521ead5a18c3e6edf241e522c4f261b7`
- **Verification:** **CLEAN PASS** — `python -W error verify_penning_ermakov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PenningTrapPlasmaErmakov.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 48 exact dI/dt = 0 Ermakov states, 24 self-similar velocity PDE identities, and 4 polytropic scaling laws
- Formalized 20 Init-only Lean 4.36.0 theorems including ermakov_pinney_cancellation, selfSimVel_exact_eq, and ermakovNum_nonneg (ALL_ZERO_BAD)
