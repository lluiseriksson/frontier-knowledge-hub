# Sweep #28350 — Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention (`arXiv:2612.08728`, Cycle #3224)

- **Date:** 2026-12-10
- **Paper:** *Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention*, `arXiv:2612.08728` (`Computation and Language / Machine Learning (cs.CL; cs.LG)`)
- **Contribution:** [#25479 — `contributions/2026-12-10_solar_delta_attention/NOTE.md`](../contributions/2026-12-10_solar_delta_attention/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28255` | **Verifier SHA-256:** `1c15c9f35e727505a630731858e083c18ed959c238951040b23f90cafd6a9597`
- **Verification:** **CLEAN PASS** — `python -W error verify_solar_delta_attention.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SolarDeltaAttention.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q linear-attention suites confirming exact state match between sequential and chunkwise WY updates, exact output equivalence, and (I+L)(I+L)^{-1}=I_3
- Formalized 20 Init-only Lean 4.36.0 theorems including gated_delta_rank_one_update, unit_lower_tri_2x2_inverse, and wy_projector_orthogonal (ALL_ZERO_BAD)
