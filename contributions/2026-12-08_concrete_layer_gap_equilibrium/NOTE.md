# Graph-Based Deep Learning for Compressive Behavior of 3D-Printed Concrete Columns across Layers (`arXiv:2612.11428`)

- **Cycle:** `#2155` | **Contrib:** `#18821` | **Sweep:** `#20607`
- **Opportunity ID:** `OPP-2026-12-08-20637`
- **Domain:** `Graph Neural Continuum Mechanics & Interlayer Contact (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_concrete_layer_gap_equilibrium.py`](./verify_concrete_layer_gap_equilibrium.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d701381cc4e406081fdcf577493edf49ec38757c97c1efb0c1e7168b5aa13e1f`
- **Lean 4.36.0 Module:** [`lean/ConcreteLayerGapEquilibrium.lean`](./lean/ConcreteLayerGapEquilibrium.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normal interlayer contact gap g_n = (x2 - x1) . n1 translation invariance, linearity, and Piola-Kirchhoff equilibrium residual cancellation.

- Verified 3 exact-Q 3D normal contact configurations with rigid shift invariance and zero tangential slip invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including normalGap3_add_disp, normalGap3_neg_disp, and tractionSum_add_layers (ALL_ZERO_BAD)
