# RIPPLE: Exploiting Token Stability Propagation for Efficient Diffusion LLM Decoding (`arXiv:2612.09434`)

- **Cycle:** `#2958` | **Contrib:** `#24103` | **Sweep:** `#26749`
- **Opportunity ID:** `OPP-2026-12-10-26654`
- **Domain:** `Artificial Intelligence & Diffusion Language Models (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_ripple_decoding.py`](./verify_ripple_decoding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9a6eeeca8123487833bd5438bb1e65bede64028dc581327825bb5cc35a2db4e3`
- **Lean 4.36.0 Module:** [`RIPPLEDiffusionDecoding.lean`](./RIPPLEDiffusionDecoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete masked/unmasked token conservation |M_t| + |U_t| = L across denoising trajectories, step-wise monotonic acceptance telescoping sum = L, and simplex max-confidence pigeonhole lower bounds s_j^t >= 1/|V|.

- Verified 3 exact-Q/Nat suites covering mask cardinality conservation, 3/4-token simplex max-probability pigeonhole bounds, and cumulative acceptance schedules
- Formalized 20 Init-only Lean 4.36.0 theorems including unmask_step_conservation, simplex_pigeonhole_4, and three_step_telescoping (ALL_ZERO_BAD)
