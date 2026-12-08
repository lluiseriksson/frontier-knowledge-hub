# Sweep #18690 — Tokenizer-Aware Myhill-Nerode L1/L2 DFA Tables for GPU Constrained Decoding (`arXiv:2612.09790`, Cycle #1573)

- **Date:** 2026-12-08
- **Paper:** *FACT: Function-call Agent Constrained decoding with Throughput-oriented GPU acceleration*, `arXiv:2612.09790` (`Formal Languages, Compilers & GPU Systems for LLMs (cs.CL, cs.FL, cs.DC)`)
- **Contribution:** [#17423 — `contributions/2026-12-08_fact_dfa_schema_decoding/NOTE.md`](../contributions/2026-12-08_fact_dfa_schema_decoding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18720` | **Lemma ID:** `LEM-2026-12-08-333316932`
- **Verification:** **CLEAN PASS** — python -W error verify_fact_dfa_schema_decoding.py -> CHECKS=6843/6843, OVERALL: ALL PASS; lean -DwarningAsError=true FactDfaSchemaDecoding.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a8b77fa058533e135c6b29f4e893b1863fd93a0a42b9098ed8994e88a09a25b4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Myhill-Nerode token-column equivalence quotient verification collapsing |Q|x|V| transition tables into compact L1 (V->C) + L2 (Q x C) GPU tables (>2x smaller)
Exhaustive 6843-check bit-for-bit behavioral equivalence proving L2[q, L1[tok]] matches dense DFA legality and next-state transitions on every (state, token) pair
Exact batched multi-schema decode trace simulation verifying synchronous mask-and-update execution with 100% schema validity and invariant offset pooling
