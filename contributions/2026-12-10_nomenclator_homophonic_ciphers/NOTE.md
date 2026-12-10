# Nomenclator: Compiled Homophonic Ciphers for Confidential LLM Requests (`arXiv:2612.09174`)

- **Cycle:** `#3052` | **Contrib:** `#24567` | **Sweep:** `#27288`
- **Opportunity ID:** `OPP-2026-12-10-27193`
- **Domain:** `Cryptography and Security (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_nomenclator_ciphers.py`](./verify_nomenclator_ciphers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b822f701c5ca0cb8ea5fa6ae640f24daf9e5fadfe9a28d0ca66203d066184f74`
- **Lean 4.36.0 Module:** [`NomenclatorHomophonicCiphers.lean`](./NomenclatorHomophonicCiphers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact homophonic pattern law partition h + h*(h - 1) = h^2 and falling-factorial likelihood lem:likelihood / eq:patternlaw, add-one code budget flattening prop:flat, and exact compiled LLM logit preservation prop:compile.

- Verified 3 exact-Q/combinatorial cryptographic suites over B=6 codebooks covering homophone pattern likelihoods, flattening budgets, and compiled dot products
- Formalized 20 Init-only Lean 4.36.0 theorems including pattern_length2_partition, compiled_logit_dot_eq, and falling_factorial_two_pos (ALL_ZERO_BAD)
