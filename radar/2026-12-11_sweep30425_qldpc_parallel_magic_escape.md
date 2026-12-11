# Sweep #30425 — Parallel escape of cultivated magic states into quantum LDPC codes (`arXiv:2612.17257`, Cycle #3519)

- **Date:** 2026-12-11
- **Paper:** *Parallel escape of cultivated magic states into quantum LDPC codes*, `arXiv:2612.17257` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27274 — `contributions/2026-12-11_qldpc_parallel_magic_escape/NOTE.md`](../contributions/2026-12-11_qldpc_parallel_magic_escape/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30330` | **Verifier SHA-256:** `a6919b046cdc643a540c2ca5da707408dd3b4c2ad5205b994e57a31fb31c4dbe`
- **Verification:** **CLEAN PASS** — `python -W error verify_qldpc_parallel_magic_escape.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QldpcParallelMagicEscape.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q qLDPC-magic suites confirming [[56,8,6]] / [[72,12,6]] / [[144,12,12]] rates, sub-10^-6 & 3.95e-9 infidelities, and spacetime cost V_T
- Formalized 20 Init-only Lean 4.36.0 theorems including rate_ordering_gross_lt_bb56, gross_p4_acceptance_exceeds_third, and t_axis_coupling_half_bounds (ALL_ZERO_BAD)
