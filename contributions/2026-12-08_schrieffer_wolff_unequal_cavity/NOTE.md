# Entangling two qubits with unequal couplings to a common cavity (`arXiv:2612.11491`)

- **Cycle:** `#1981` | **Contrib:** `#18492` | **Sweep:** `#19988`
- **Opportunity ID:** `OPP-2026-12-08-20018`
- **Domain:** `Cavity QED & Dispersive Entanglement (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_schrieffer_wolff_unequal_cavity.py`](./verify_schrieffer_wolff_unequal_cavity.py) — `CHECKS=16`, `OVERALL: ALL PASS`, `CERT_SHA256=6db3e154d6c542bf87ab45ead2cfb9cbf2a276c601e03511ce9fa119e243ee5b`
- **Lean 4.36.0 Module:** [`lean/SchriefferWolffUnequalCavity.lean`](./lean/SchriefferWolffUnequalCavity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves second-order Schrieffer-Wolff elimination V + [S, H0] = 0 -> [S, V] + (1/2)[S, [S, H0]] = (1/2)[S, V] and asymmetric exchange g1*g2*(1/d1 + 1/d2)/2.

- Verified 16 exact-Q dispersive cavity-qubit operator commutators, flip-flop exchange strengths, and unitary propagator checks
- Formalized 20 Init-only Lean 4.36.0 theorems for SW second-order cancellation, Lie bracket antisymmetry, and dispersive coupling trace bounds (ALL_ZERO_BAD)
