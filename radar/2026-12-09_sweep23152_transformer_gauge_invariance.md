# Sweep #23152 — Extracting Parameters from Deep Transformers (`arXiv:2612.10685`, Cycle #2476)

- **Date:** 2026-12-09
- **Paper:** *Extracting Parameters from Deep Transformers*, `arXiv:2612.10685` (`Transformer Cryptanalytic Extraction & Continuous Gauge Invariances (cs.LG, cs.CR)`)
- **Contribution:** [#20981 — `contributions/2026-12-09_transformer_gauge_invariance/NOTE.md`](../contributions/2026-12-09_transformer_gauge_invariance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22678` | **Verifier SHA-256:** `a9087796ddb9665258c726d04277d37c15d1ca73b40ad40b8842da2c70dfdb8e`
- **Verification:** **CLEAN PASS** — `python -W error verify_transformer_gauge_invariance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TransformerGaugeInvariance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q matrix OV/SwiGLU gauge conservation, rotary 2D commutator vanishing, and rank-codimension H - 1 <= (d-r)(k_OV-r) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including swiglu_scale_gauge, codim_head_bound_lift, and codim_antitone_rank (ALL_ZERO_BAD)
