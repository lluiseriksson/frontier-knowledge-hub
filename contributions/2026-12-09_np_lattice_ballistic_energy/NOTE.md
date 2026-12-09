# Ballistic energy transport in lattice model with NP symmetric cubic and quartic nonlinearities (`arXiv:2612.10759`)

- **Cycle:** `#2439` | **Contrib:** `#20565` | **Sweep:** `#22671`
- **Opportunity ID:** `OPP-2026-12-09-22261`
- **Domain:** `NP-Symmetric Ballistic Lattice Nonlinearities (physics.class-ph, nlin.CD)`
- **Python Verifier (`-W error`):** [`verify_np_lattice_ballistic_energy.py`](./verify_np_lattice_ballistic_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=774ad7d91c0b58c2cc7b32d6f0a7a31a8042aebf5e3fb22c19ace6de4a620e9d`
- **Lean 4.36.0 Module:** [`lean/NpLatticeBallisticEnergy.lean`](./lean/NpLatticeBallisticEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies lattice Hamiltonian nonnegativity, translation & parity invariances, odd-mode selector (1 - (-1)^r)/2, and cubic/quartic parity flips.

- Verified 3 exact-Q quadratic Hamiltonian translation/parity invariance, odd-mode selector, and cubic parity flip checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ham2_translation_invariant, ham2_parity, and np_diff_cubic_parity (ALL_ZERO_BAD)
