# Sweep #28311 — Partition-Rank Bounds for Adversarial Half-Duplex Communication and the Complexity of Inner Product (`arXiv:2612.08843`, Cycle #3185)

- **Date:** 2026-12-10
- **Paper:** *Partition-Rank Bounds for Adversarial Half-Duplex Communication and the Complexity of Inner Product*, `arXiv:2612.08843` (`Computational Complexity / Information Theory (cs.CC; cs.IT)`)
- **Contribution:** [#25440 — `contributions/2026-12-10_half_duplex_partition_rank/NOTE.md`](../contributions/2026-12-10_half_duplex_partition_rank/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28216` | **Verifier SHA-256:** `7a260f073933bd693d23d4e039b2982ac856989edb14493a5f2b52c7ee2b60f3`
- **Verification:** **CLEAN PASS** — `python -W error verify_half_duplex_partition_rank.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HalfDuplexPartitionRank.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q inner-product rank suites confirming rk_Q(I_0)=2^n, rk_Q(I_1)=2^n-1, and sum <= 2^{Ca(IP_n)} across n in {2,3,4}
- Formalized 20 Init-only Lean 4.36.0 theorems including ip_rank_sum_below_ca_bound, two_pow_lt_three_pow, and chain_cs_le_ca (ALL_ZERO_BAD)
