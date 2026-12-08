# Higher-Order Corrections to the Quark Effective Weak Mixing Angle (`arXiv:2612.11294`)

- **Cycle:** `#2191` | **Contrib:** `#18857` | **Sweep:** `#20643`
- **Opportunity ID:** `OPP-2026-12-08-20673`
- **Domain:** `Electroweak Precision Physics & Quark Neutral Currents (hep-ph, hep-ex, hep-th)`
- **Python Verifier (`-W error`):** [`verify_quark_weak_mixing_angle_vertex.py`](./verify_quark_weak_mixing_angle_vertex.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=2c22931bb921cab79f4bf9e4d8c76b4bd5f7ab69d82ca3476d98c31ce0ecdcb7`
- **Lean 4.36.0 Module:** [`lean/QuarkWeakMixingAngleVertex.lean`](./lean/QuarkWeakMixingAngleVertex.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Standard-Model quark vector/axial Z-couplings g_v^f, g_a^f and exact Born effective weak mixing angle identity s_eff^2 = s_w^2.

- Verified 4 exact-Q fermion weak-isospin/charge multiplets confirming Born mixing cancellation and vector shift linearity
- Formalized 20 Init-only Lean 4.36.0 theorems including tree_cancel_num, sEffNum_tree_identity, and gvScaled_up_quarks_diff (ALL_ZERO_BAD)
