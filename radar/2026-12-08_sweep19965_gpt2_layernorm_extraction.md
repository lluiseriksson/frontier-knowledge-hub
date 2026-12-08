# Sweep #19965 — Full-parameter Extraction of GPT-2 (`arXiv:2612.10948`, Cycle #1958)

- **Date:** 2026-12-08
- **Paper:** *Full-parameter Extraction of GPT-2*, `arXiv:2612.10948` (`Cryptography and Security (cs.CR)`)
- **Contribution:** [#18469 — `contributions/2026-12-08_gpt2_layernorm_extraction/NOTE.md`](../contributions/2026-12-08_gpt2_layernorm_extraction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19995` | **Verifier SHA-256:** `52dd17bfec1f1d0a089ab64f3258ed28f79425fe551400c8f855ef2dc90858bb`
- **Verification:** **CLEAN PASS** — `python -W error verify_gpt2_layernorm_extraction.py` -> `CHECKS=54`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Gpt2LayerNormExtraction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 54 exact-Q centering idempotence Pi^2=Pi, tangent rank-(d-2) projections D_u^2=D_u, null vectors, and canonical attention gauge invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including centeredCoord_shift_invariant, centered_two_sum_zero, and tangentRank_add_two (ALL_ZERO_BAD)
