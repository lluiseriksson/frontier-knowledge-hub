# Extracting Parameters from Deep Transformers (`arXiv:2612.10685`)

- **Cycle:** `#2476` | **Contrib:** `#20981` | **Sweep:** `#23152`
- **Opportunity ID:** `OPP-2026-12-09-22678`
- **Domain:** `Transformer Cryptanalytic Extraction & Continuous Gauge Invariances (cs.LG, cs.CR)`
- **Python Verifier (`-W error`):** [`verify_transformer_gauge_invariance.py`](./verify_transformer_gauge_invariance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a9087796ddb9665258c726d04277d37c15d1ca73b40ad40b8842da2c70dfdb8e`
- **Lean 4.36.0 Module:** [`lean/TransformerGaugeInvariance.lean`](./lean/TransformerGaugeInvariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies OV inverse-pair gauge invariance (C V)(O C^-1), RoPE block-rotation commutators S R = R S, and rank-codimension head bounds.

- Verified 3 exact-Q matrix OV/SwiGLU gauge conservation, rotary 2D commutator vanishing, and rank-codimension H - 1 <= (d-r)(k_OV-r) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including swiglu_scale_gauge, codim_head_bound_lift, and codim_antitone_rank (ALL_ZERO_BAD)
