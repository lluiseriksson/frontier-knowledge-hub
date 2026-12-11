# Parallel escape of cultivated magic states into quantum LDPC codes (`arXiv:2612.17257`)

- **Cycle:** `#3519` | **Contrib:** `#27274` | **Sweep:** `#30425`
- **Opportunity ID:** `OPP-2026-12-11-30330`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_qldpc_parallel_magic_escape.py`](./verify_qldpc_parallel_magic_escape.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a6919b046cdc643a540c2ca5da707408dd3b4c2ad5205b994e57a31fb31c4dbe`
- **Lean 4.36.0 Module:** [`QldpcParallelMagicEscape.lean`](./QldpcParallelMagicEscape.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parallel T-state escape rates into qLDPC host blocks ([[56,8,6]] rate 1/7 with 8.97e-7 infidelity & 1.36e4 ticks/T; [[72,12,6]] rate 1/6 with 2.93e-6; [[144,12,12]] Gross rate 1/12 reaching 1.20e-6 at p=10^-3 and 3.95e-9 at 37.6% acceptance at p=10^-4).

- Verified 3 exact-Q qLDPC-magic suites confirming [[56,8,6]] / [[72,12,6]] / [[144,12,12]] rates, sub-10^-6 & 3.95e-9 infidelities, and spacetime cost V_T
- Formalized 20 Init-only Lean 4.36.0 theorems including rate_ordering_gross_lt_bb56, gross_p4_acceptance_exceeds_third, and t_axis_coupling_half_bounds (ALL_ZERO_BAD)
