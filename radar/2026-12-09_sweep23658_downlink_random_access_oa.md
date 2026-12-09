# Sweep #23658 — Downlink Massive Random Access: Coding Overhead within 1 + log2(e) Bits or Even Completely Eliminated (`arXiv:2612.10566`, Cycle #2537)

- **Date:** 2026-12-09
- **Paper:** *Downlink Massive Random Access: Coding Overhead within 1 + log2(e) Bits or Even Completely Eliminated*, `arXiv:2612.10566` (`Information Theory, Downlink Massive Random Access & Orthogonal Arrays (cs.IT)`)
- **Contribution:** [#21427 — `contributions/2026-12-09_downlink_random_access_oa/NOTE.md`](../contributions/2026-12-09_downlink_random_access_oa/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23563` | **Verifier SHA-256:** `9a3a06d9bf6ac6105ce4f87b937f7ef006657c8c7fe5a55736d8e2fac4c71a48`
- **Verification:** **CLEAN PASS** — `python -W error verify_downlink_random_access_oa.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DownlinkRandomAccessOa.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q orthogonal array tuple cardinality, F_Q polynomial interpolation bijectivity, and DMRA coding overhead checks
- Formalized 20 Init-only Lean 4.36.0 theorems including oa_tuple_count_monotone, codeword_len_shift, and user_partition_split (ALL_ZERO_BAD)
