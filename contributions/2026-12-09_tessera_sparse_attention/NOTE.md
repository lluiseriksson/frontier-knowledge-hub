# Tessera: Composing Structured Sparse Attention with Calibrated Coverage for Long-Context Prefilling (`arXiv:2612.10092`)

- **Cycle:** `#2701` | **Contrib:** `#22306` | **Sweep:** `#24712`
- **Opportunity ID:** `OPP-2026-12-09-24617`
- **Domain:** `Computation and Language & ML, Sparse Attention Coverage Calibration (cs.CL, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_tessera_sparse_attention.py`](./verify_tessera_sparse_attention.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=db4b5fd0ee8c4c4914952c7e74fe4170e03c2d8e42137b43b774c769e3522010`
- **Lean 4.36.0 Module:** [`lean/TesseraSparseAttention.lean`](./lean/TesseraSparseAttention.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sparse attention output residual o_i - tilde_o_i = (1 - m_i) * (bar_o_out - tilde_o_i) and convex-range Lipschitz bounds.

- Verified 3 exact-Q sparse attention output error identities across masked subsets and convex value bounds (<= (1 - m_i) * range(V))
- Formalized 20 Init-only Lean 4.36.0 theorems including prop_bound_cleared_denom, exact_zero_error_full_mass, and attention_convex_weights_bounds (ALL_ZERO_BAD)
