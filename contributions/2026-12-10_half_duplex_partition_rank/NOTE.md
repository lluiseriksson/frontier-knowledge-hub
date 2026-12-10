# Partition-Rank Bounds for Adversarial Half-Duplex Communication and the Complexity of Inner Product (`arXiv:2612.08843`)

- **Cycle:** `#3185` | **Contrib:** `#25440` | **Sweep:** `#28311`
- **Opportunity ID:** `OPP-2026-12-10-28216`
- **Domain:** `Computational Complexity / Information Theory (cs.CC; cs.IT)`
- **Python Verifier (`-W error`):** [`verify_half_duplex_partition_rank.py`](./verify_half_duplex_partition_rank.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7a260f073933bd693d23d4e039b2982ac856989edb14493a5f2b52c7ee2b60f3`
- **Lean 4.36.0 Module:** [`HalfDuplexPartitionRank.lean`](./HalfDuplexPartitionRank.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies IP_n partition-rank sum rk(I_0)+rk(I_1) = 2*2^n - 1 < 2^{n+1} thm:main-rank/thm:main-ip, adversarial vs classical half-duplex complexity chain eq:chain, and 2^h vs 3^h trajectory bounds.

- Verified 3 exact-Q inner-product rank suites confirming rk_Q(I_0)=2^n, rk_Q(I_1)=2^n-1, and sum <= 2^{Ca(IP_n)} across n in {2,3,4}
- Formalized 20 Init-only Lean 4.36.0 theorems including ip_rank_sum_below_ca_bound, two_pow_lt_three_pow, and chain_cs_le_ca (ALL_ZERO_BAD)
