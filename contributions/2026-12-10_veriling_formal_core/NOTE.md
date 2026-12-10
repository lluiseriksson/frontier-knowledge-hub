# VeriLing: A Linguistic Measurement Framework with a Formally Verified Core (`arXiv:2612.08710`)

- **Cycle:** `#3231` | **Contrib:** `#25486` | **Sweep:** `#28357`
- **Opportunity ID:** `OPP-2026-12-10-28262`
- **Domain:** `Computation and Language / Artificial Intelligence (cs.CL; cs.AI)`
- **Python Verifier (`-W error`):** [`verify_veriling_formal_core.py`](./verify_veriling_formal_core.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1a727e864551d8a4770d44db1568ba39b460971c925a9d5247b4fac8d6b0e454`
- **Lean 4.36.0 Module:** [`VerilingFormalCore.lean`](./VerilingFormalCore.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies overt+reduced relative clause bound ORC_overt + ORC_reduced <= |relClauses|, noun-stack minimum length 3 and density 25 per 1000 tokens, and three-valued audit partition ok/viol/unk eq:status.

- Verified 3 exact linguistic measurement suites confirming clause-count bounds, noun-stack density rho_f=25, and three-valued status audit partition
- Formalized 20 Init-only Lean 4.36.0 theorems including orc_clause_count_bound, noun_stack_min_len, and closure_monotone_inflate (ALL_ZERO_BAD)
