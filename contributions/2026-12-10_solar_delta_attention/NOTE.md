# Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention (`arXiv:2612.08728`)

- **Cycle:** `#3224` | **Contrib:** `#25479` | **Sweep:** `#28350`
- **Opportunity ID:** `OPP-2026-12-10-28255`
- **Domain:** `Computation and Language / Machine Learning (cs.CL; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_solar_delta_attention.py`](./verify_solar_delta_attention.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1c15c9f35e727505a630731858e083c18ed959c238951040b23f90cafd6a9597`
- **Lean 4.36.0 Module:** [`SolarDeltaAttention.lean`](./SolarDeltaAttention.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact equivalence between sequential gated delta-rule updates eq:gdn and chunkwise WY representation eq:ut/eq:wu, causal chunk output match O_chunk == S^T Q eq:out, and exact 3x3 lower-triangular inverse.

- Verified 3 exact-Q linear-attention suites confirming exact state match between sequential and chunkwise WY updates, exact output equivalence, and (I+L)(I+L)^{-1}=I_3
- Formalized 20 Init-only Lean 4.36.0 theorems including gated_delta_rank_one_update, unit_lower_tri_2x2_inverse, and wy_projector_orthogonal (ALL_ZERO_BAD)
