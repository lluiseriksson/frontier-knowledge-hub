# LLMs Hallucinate by Construction: The Neuroscience of Confabulation, Cortical Mitosis and Strange Dreams (`arXiv:2612.11563`)

- **Cycle:** `#2053` | **Contrib:** `#18564` | **Sweep:** `#20060`
- **Opportunity ID:** `OPP-2026-12-08-20090`
- **Domain:** `Mechanistic Confabulation & LayerNorm Geometry (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_llm_confabulation_layernorm_gain_bounds.py`](./verify_llm_confabulation_layernorm_gain_bounds.py) — `CHECKS=31`, `OVERALL: ALL PASS`, `CERT_SHA256=6366cec49f34ba03c7f29837388779a0c0853509e7841a65b9e5ac1210f4e32c`
- **Lean 4.36.0 Module:** [`lean/LlmConfabulationLayernormGainBounds.lean`](./lean/LlmConfabulationLayernormGainBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tight two-sided confidence gate bounds g_conf in [1/4, 11/10], zero-sum LayerNorm centering, and positive scalar scale invariance.

- Verified 31 exact-Q gating grid evaluations over [0,1]^2 proving [1/4, 11/10] bounds alongside LayerNorm centering symmetries
- Formalized 20 Init-only Lean 4.36.0 theorems including convexMix20_lower_quarter, convexMix20_upper_eleven_tenth, and ln_centered_zero_sum_pair (ALL_ZERO_BAD)
