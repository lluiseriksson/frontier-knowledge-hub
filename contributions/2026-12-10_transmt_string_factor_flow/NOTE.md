# TranSMT: Joint Semantic Reasoning for String Transformation Constraints (`arXiv:2612.09621`)

- **Cycle:** `#2882` | **Contrib:** `#23647` | **Sweep:** `#26228`
- **Opportunity ID:** `OPP-2026-12-10-26133`
- **Domain:** `Automated Reasoning & String Solving, Semantic String Flow (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_transmt_string_flow.py`](./verify_transmt_string_flow.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=be2b33ec804df5e311f46ce50552d00b586482d5acfdf2244eb0844da08c127d`
- **Lean 4.36.0 Module:** [`TranSMTStringFlow.lean`](./TranSMTStringFlow.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies canonical factor-occurrence flow c_v = p_v + sum_a c_{av} = s_v + sum_a c_{va} across lengths 1..3, replacement fixed-point equivalence, deletion length law, and PCP Parikh balance.

- Verified 3 exact symbolic suites covering canonical factor-occurrence conservation on ababaab, eq:deletion/lem:ra-fixed, and balanced two-tile PCP Parikh cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including factor_flow_prefix_suffix_conservation, parikh_balance_two_tiles, and deletion_length_identity (ALL_ZERO_BAD)
