# Dual Pre-canonical bases and Catalan symmetric functions (`arXiv:2612.10005`)

- **Cycle:** `#2732` | **Contrib:** `#22752` | **Sweep:** `#25188`
- **Opportunity ID:** `OPP-2026-12-09-25093`
- **Domain:** `Combinatorics & Representation Theory, Catalan Symmetric Functions (math.CO, math.RT)`
- **Python Verifier (`-W error`):** [`verify_catalan_precano_bases.py`](./verify_catalan_precano_bases.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=981fdf6b1328ffcbf7d4a7daa2de13b97945229563adc6740a27a83697e2a8c9`
- **Lean 4.36.0 Module:** [`lean/CatalanSymmetricPreCanoBases.lean`](./lean/CatalanSymmetricPreCanoBases.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies additive simple-root height under dominance order [3,2,5], Delta_n^{>=k} upper-ideal closure, and Segner Catalan recurrence (C_6=132).

- Verified 3 exact-Z/Q suites over additive root heights [3,2,5], upper-order ideal closure (n=5), alternating binomial IE, and Catalan recurrence C_6=132
- Formalized 20 Init-only Lean 4.36.0 theorems including dom3_antisymm, height3_nonneg_of_dom, and upperIdeal_closure (ALL_ZERO_BAD)
