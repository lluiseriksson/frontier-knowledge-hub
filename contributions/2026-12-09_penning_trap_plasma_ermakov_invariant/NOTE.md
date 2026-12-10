# Large amplitude oscillations and invariants for collisional cold electron-neutral plasma in a time-dependent harmonic Penning-Malmberg trap (`arXiv:2612.10034`)

- **Cycle:** `#2723` | **Contrib:** `#22743` | **Sweep:** `#25179`
- **Opportunity ID:** `OPP-2026-12-09-25084`
- **Domain:** `Plasma & Mathematical Physics, Penning-Malmberg Ermakov Invariant (physics.plasm-ph, math-ph)`
- **Python Verifier (`-W error`):** [`verify_penning_ermakov.py`](./verify_penning_ermakov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=965871090399fa726dab88ac857a722e521ead5a18c3e6edf241e522c4f261b7`
- **Lean 4.36.0 Module:** [`lean/PenningTrapPlasmaErmakov.lean`](./lean/PenningTrapPlasmaErmakov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Ermakov-Lewis invariant dI/dt = 0 over 48 parameter regimes, self-similar velocity PDE identity, and polytropic scaling.

- Verified 3 exact-Q suites over 48 exact dI/dt = 0 Ermakov states, 24 self-similar velocity PDE identities, and 4 polytropic scaling laws
- Formalized 20 Init-only Lean 4.36.0 theorems including ermakov_pinney_cancellation, selfSimVel_exact_eq, and ermakovNum_nonneg (ALL_ZERO_BAD)
