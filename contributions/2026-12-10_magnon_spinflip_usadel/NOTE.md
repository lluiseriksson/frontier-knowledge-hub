# Magnon-Driven Spin-Flip Transitions in a Ferromagnetic Insulator/Superconductor Hybrid (`arXiv:2612.09173`)

- **Cycle:** `#3053` | **Contrib:** `#24568` | **Sweep:** `#27289`
- **Opportunity ID:** `OPP-2026-12-10-27194`
- **Domain:** `Condensed Matter & Superconductivity (cond-mat.supr-con)`
- **Python Verifier (`-W error`):** [`verify_magnon_usadel.py`](./verify_magnon_usadel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=70ef6cc9b834decd340c34bd629cc3adf97a95b5e65adedf8cfeb344f31defa1`
- **Lean 4.36.0 Module:** [`MagnonSpinflipUsadel.lean`](./MagnonSpinflipUsadel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quasiclassical Usadel Green's function normalization (g')^2 = I_2 and tr([H', g']) = 0 via 3-4-12-13 Pythagorean quadruple main:usadelrf, and Landau-Lifshitz-Gilbert magnetization norm conservation M . (dM/dt) = 0 main:llg.

- Verified 3 exact-Q complex matrix & 3D vector suites covering Usadel Pauli normalization, Keldysh commutator trace vanishing, and LLG torque orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including usadel_pauli_diag_cleared, llg_torque_orthog, and matrix_commutator_trace_zero (ALL_ZERO_BAD)
