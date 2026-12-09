# Voltage-phasor Divider (`arXiv:2612.10196`)

- **Cycle:** `#2658` | **Contrib:** `#21893` | **Sweep:** `#24224`
- **Opportunity ID:** `OPP-2026-12-09-24129`
- **Domain:** `Systems and Control, Power Network Voltage Dividers (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_voltage_phasor_divider_graph.py`](./verify_voltage_phasor_divider_graph.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6bb8a9d193ed8bbeaea1319ec67c5aa269cbb1fd023924988b78da711b2bc727`
- **Lean 4.36.0 Module:** [`lean/VoltagePhasorDividerGraph.lean`](./lean/VoltagePhasorDividerGraph.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies susceptance Laplacian quadratic form v^T Lambda v = sum_e w_e*(v_f - v_t)^2 >= 0, uniform nullspace 1 in ker(Lambda), and ideal divider split.

- Verified 3 exact-Q graph Laplacian incidence energy conservation, uniform-voltage kernel vanishing, and exact voltage-divider ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including laplacian_two_node_equals_dirichlet, divider_conservation, and dirichlet_strict_pos (ALL_ZERO_BAD)
