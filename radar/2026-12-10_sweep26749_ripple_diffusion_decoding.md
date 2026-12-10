# Sweep #26749 — RIPPLE: Exploiting Token Stability Propagation for Efficient Diffusion LLM Decoding (`arXiv:2612.09434`, Cycle #2958)

- **Date:** 2026-12-10
- **Paper:** *RIPPLE: Exploiting Token Stability Propagation for Efficient Diffusion LLM Decoding*, `arXiv:2612.09434` (`Artificial Intelligence & Diffusion Language Models (cs.AI)`)
- **Contribution:** [#24103 — `contributions/2026-12-10_ripple_diffusion_decoding/NOTE.md`](../contributions/2026-12-10_ripple_diffusion_decoding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26654` | **Verifier SHA-256:** `9a6eeeca8123487833bd5438bb1e65bede64028dc581327825bb5cc35a2db4e3`
- **Verification:** **CLEAN PASS** — `python -W error verify_ripple_decoding.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RIPPLEDiffusionDecoding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/Nat suites covering mask cardinality conservation, 3/4-token simplex max-probability pigeonhole bounds, and cumulative acceptance schedules
- Formalized 20 Init-only Lean 4.36.0 theorems including unmask_step_conservation, simplex_pigeonhole_4, and three_step_telescoping (ALL_ZERO_BAD)
