# Downlink Massive Random Access: Coding Overhead within 1 + log2(e) Bits or Even Completely Eliminated (`arXiv:2612.10566`)

- **Cycle:** `#2537` | **Contrib:** `#21427` | **Sweep:** `#23658`
- **Opportunity ID:** `OPP-2026-12-09-23563`
- **Domain:** `Information Theory, Downlink Massive Random Access & Orthogonal Arrays (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_downlink_random_access_oa.py`](./verify_downlink_random_access_oa.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9a3a06d9bf6ac6105ce4f87b937f7ef006657c8c7fe5a55736d8e2fac4c71a48`
- **Lean 4.36.0 Module:** [`lean/DownlinkRandomAccessOa.lean`](./lean/DownlinkRandomAccessOa.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies index-unity orthogonal array OA(q^k; n, k, q, 1) zero-overhead achievability, Vandermonde F_q interpolation uniqueness, and DMRA expected length bound.

- Verified 3 exact-Q orthogonal array tuple cardinality, F_Q polynomial interpolation bijectivity, and DMRA coding overhead checks
- Formalized 20 Init-only Lean 4.36.0 theorems including oa_tuple_count_monotone, codeword_len_shift, and user_partition_split (ALL_ZERO_BAD)
