# Auditing and Extending Constant-Memory Hybrid Reasoning Models: Theory, Intervention-Based Diagnostics, and Transactional Serving on EdgeRock-4B (`arXiv:2612.10981`)

- **Cycle:** `#1970` | **Contrib:** `#18481` | **Sweep:** `#19977`
- **Opportunity ID:** `OPP-2026-12-08-20007`
- **Domain:** `Machine Learning & Hybrid Recurrent Reasoning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_edgerock_hybrid_memory_invariants.py`](./verify_edgerock_hybrid_memory_invariants.py) — `CHECKS=16`, `OVERALL: ALL PASS`, `CERT_SHA256=41837869e852e20def7f9457e41ecdb779038d9c8728db44f9bf21681ea3e3f0`
- **Lean 4.36.0 Module:** [`lean/EdgeRockHybridMemoryInvariants.lean`](./lean/EdgeRockHybridMemoryInvariants.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives immutable top-K merge associativity, nondecreasing full-bank thresholds, and SO(2) RoPE relative-position bilinear invariants in constant-memory hybrid LLMs.

- Verified 16 exact-Q SO(2) RoPE orthogonal rotations, relative-phase inner products, and top-K bank merge associativity
- Formalized 20 Init-only Lean 4.36.0 theorems including rotNormSq2_identity, relPosGap_shift, and topk_merge_card_bound (ALL_ZERO_BAD)
