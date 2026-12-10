# Dephasing Records Quantum Distance (`arXiv:2612.09354`)

- **Cycle:** `#2984` | **Contrib:** `#24129` | **Sweep:** `#26775`
- **Opportunity ID:** `OPP-2026-12-10-26680`
- **Domain:** `Mesoscale & Nanoscale Condensed Matter Physics (cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_dephasing_quantum_dist.py`](./verify_dephasing_quantum_dist.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7e0fdb4312899e5a6f22fed3d4c443075bb36ee6f947f025a7a85d9893dc3f46`
- **Lean 4.36.0 Module:** [`DephasingQuantumDistance.lean`](./DephasingQuantumDistance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Haldane-like band vector gap floor d_z = 3 + cos(...) + cos(...) >= 1 eq:band-model, symmetric Landauer-Buttiker Kirchhoff current conservation eq:kirchhoff, Joule power nonnegativity, and quantum metric moment PSD/CS eq:metric-moment.

- Verified 3 exact-Q suites covering rational Pythagorean Brillouin points, 4-node Landauer-Buttiker Kirchhoff balance/power, and bond-moment Cauchy-Schwarz
- Formalized 20 Init-only Lean 4.36.0 theorems including kirchhoff_three_node_sum, joule_power_edge_identity, and metric_two_bond_cs (ALL_ZERO_BAD)
