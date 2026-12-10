# Sweep #28357 — VeriLing: A Linguistic Measurement Framework with a Formally Verified Core (`arXiv:2612.08710`, Cycle #3231)

- **Date:** 2026-12-10
- **Paper:** *VeriLing: A Linguistic Measurement Framework with a Formally Verified Core*, `arXiv:2612.08710` (`Computation and Language / Artificial Intelligence (cs.CL; cs.AI)`)
- **Contribution:** [#25486 — `contributions/2026-12-10_veriling_formal_core/NOTE.md`](../contributions/2026-12-10_veriling_formal_core/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28262` | **Verifier SHA-256:** `1a727e864551d8a4770d44db1568ba39b460971c925a9d5247b4fac8d6b0e454`
- **Verification:** **CLEAN PASS** — `python -W error verify_veriling_formal_core.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VerilingFormalCore.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact linguistic measurement suites confirming clause-count bounds, noun-stack density rho_f=25, and three-valued status audit partition
- Formalized 20 Init-only Lean 4.36.0 theorems including orc_clause_count_bound, noun_stack_min_len, and closure_monotone_inflate (ALL_ZERO_BAD)
