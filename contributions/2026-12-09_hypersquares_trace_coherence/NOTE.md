# Hypersquares (`arXiv:2612.10098`)

- **Cycle:** `#2699` | **Contrib:** `#22304` | **Sweep:** `#24710`
- **Opportunity ID:** `OPP-2026-12-09-24615`
- **Domain:** `Mathematical Logic & Set Theory, Hypersquares & Large Cardinals (math.LO)`
- **Python Verifier (`-W error`):** [`verify_hypersquares_trace_coherence.py`](./verify_hypersquares_trace_coherence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bebc0acd2c008ae6a2337050551c43ccc00afba8a415f97fc322f73fd24b8059`
- **Lean 4.36.0 Module:** [`lean/HypersquaresTraceCoherence.lean`](./lean/HypersquaresTraceCoherence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hypersquare trace coherence trace(L_mubar, beta) = trace(L_mu, alpha) & beta, ordinal truncation idempotence, and reflection monotonicity.

- Verified 3 exact-integer coherent trace tree realizations across nested ordinals and reflection truncation consistency
- Formalized 20 Init-only Lean 4.36.0 theorems including coherence_truncation_subset, trace_cap_idempotent, and indesc_strict_gap (ALL_ZERO_BAD)
