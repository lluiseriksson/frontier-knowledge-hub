# A Spatially Structured Field-to-LLM Interface for Scientific Numerical Reasoning (`arXiv:2612.15417`)

- **Cycle:** `#3425` | **Contrib:** `#26795` | **Sweep:** `#29886`
- **Opportunity ID:** `OPP-2026-12-11-29791`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_field_to_llm_spatial_interface.py`](./verify_field_to_llm_spatial_interface.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=00f46120d7448adee352bfff22ae416f884f6e5e5b1d909da2938c1f4e4f0a34`
- **Lean 4.36.0 Module:** [`FieldToLlmSpatialInterface.lean`](./FieldToLlmSpatialInterface.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rectangular spatial-block Euclidean indexing (r - r_j)*b_c + (c - c_j) = a - 1, auxiliary Huber_1 value reconstruction loss C1 continuity & masked normalization (eq:value-loss), and 256-dim Fourier feature encoding with 92.54% MCQ / 76.31% generative accuracy.

- Verified 3 exact-Q spatial-LLM suites confirming rectangular block index bijection, Huber_1 C1 smoothness & masked loss 37/96, and 256-d Fourier positional basis
- Formalized 20 Init-only Lean 4.36.0 theorems including block_index_euclidean_reconstruct, huber_linear_branch_nonneg, and gated_cross_attention_bounded (ALL_ZERO_BAD)
