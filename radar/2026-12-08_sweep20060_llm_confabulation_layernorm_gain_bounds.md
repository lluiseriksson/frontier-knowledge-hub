# Sweep #20060 — LLMs Hallucinate by Construction: The Neuroscience of Confabulation, Cortical Mitosis and Strange Dreams (`arXiv:2612.11563`, Cycle #2053)

- **Date:** 2026-12-08
- **Paper:** *LLMs Hallucinate by Construction: The Neuroscience of Confabulation, Cortical Mitosis and Strange Dreams*, `arXiv:2612.11563` (`Mechanistic Confabulation & LayerNorm Geometry (cs.LG)`)
- **Contribution:** [#18564 — `contributions/2026-12-08_llm_confabulation_layernorm_gain_bounds/NOTE.md`](../contributions/2026-12-08_llm_confabulation_layernorm_gain_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20090` | **Verifier SHA-256:** `6366cec49f34ba03c7f29837388779a0c0853509e7841a65b9e5ac1210f4e32c`
- **Verification:** **CLEAN PASS** — `python -W error verify_llm_confabulation_layernorm_gain_bounds.py` -> `CHECKS=31`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LlmConfabulationLayernormGainBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 31 exact-Q gating grid evaluations over [0,1]^2 proving [1/4, 11/10] bounds alongside LayerNorm centering symmetries
- Formalized 20 Init-only Lean 4.36.0 theorems including convexMix20_lower_quarter, convexMix20_upper_eleven_tenth, and ln_centered_zero_sum_pair (ALL_ZERO_BAD)
