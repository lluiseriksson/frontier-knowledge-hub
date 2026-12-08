# Full-parameter Extraction of GPT-2 (`arXiv:2612.10948`)

- **Cycle:** `#1958` | **Contrib:** `#18469` | **Sweep:** `#19965`
- **Opportunity ID:** `OPP-2026-12-08-19995`
- **Domain:** `Cryptography and Security (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_gpt2_layernorm_extraction.py`](./verify_gpt2_layernorm_extraction.py) — `CHECKS=54`, `OVERALL: ALL PASS`, `CERT_SHA256=52dd17bfec1f1d0a089ab64f3258ed28f79425fe551400c8f855ef2dc90858bb`
- **Lean 4.36.0 Module:** [`lean/Gpt2LayerNormExtraction.lean`](./lean/Gpt2LayerNormExtraction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Reduces GPT-2 residual LayerNorm and attention weights to canonical centered gauge equivalence and rank-(d-2) tangent projectors D_u = Pi - (1/d) u u^T under large-scale lambda flattening.

- Verified 54 exact-Q centering idempotence Pi^2=Pi, tangent rank-(d-2) projections D_u^2=D_u, null vectors, and canonical attention gauge invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including centeredCoord_shift_invariant, centered_two_sum_zero, and tangentRank_add_two (ALL_ZERO_BAD)
