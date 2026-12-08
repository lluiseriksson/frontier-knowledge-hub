# Sweep #20573 — MiniMax-M4: Scaling Model Intelligence Under Compute Constraints (`arXiv:2612.11484`, Cycle #2121)

- **Date:** 2026-12-08
- **Paper:** *MiniMax-M4: Scaling Model Intelligence Under Compute Constraints*, `arXiv:2612.11484` (`LLM Attention Roofline & Arithmetic Intensity (cs.AI)`)
- **Contribution:** [#18787 — `contributions/2026-12-08_minimax_msa_arithmetic_intensity/NOTE.md`](../contributions/2026-12-08_minimax_msa_arithmetic_intensity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20603` | **Verifier SHA-256:** `843e953ddc9efe6399142cd6dab301273c99fdb26336492b1582602d27c044aa`
- **Verification:** **CLEAN PASS** — `python -W error verify_minimax_msa_arithmetic_intensity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinimaxMsaArithmeticIntensity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q GQA FLOP/exponent/IO balance configurations confirming exact FLOP-to-IO roofline ceiling
- Formalized 20 Init-only Lean 4.36.0 theorems including fMma_factor, nExp_gqa, and fMma_le_gqa_cap (ALL_ZERO_BAD)
