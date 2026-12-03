# Covers and Partitions: Overlapping Community Detection on Directed Graphs: Constructive Lean 4 Universal Cover-vs-Partition Membership-Excess Identity (sum m_v = n + sum(m_v - 1))

- **Original Paper:** Gabriel H. Pizzorno, [arXiv:2612.01791](https://arxiv.org/abs/2612.01791)
- **Date (UTC):** 2026-12-03T21:00:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe7a41b12e7ba28c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_directed_cover_part.py`](src/verify_directed_cover_part.py), [`lean/DirectedCoverPart.lean`](lean/DirectedCoverPart.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gabriel H. Pizzorno ([arXiv:2612.01791](https://arxiv.org/abs/2612.01791), *Covers and Partitions: Overlapping Community Detection on Directed Graphs*) benchmark overlapping community covers against disjoint partitions on directed graphs to test when multi-membership captures extra structure.

## Our Verified Contribution

1. **Universal Cover-vs-Partition Membership-Excess Identity (sum m_v = n + sum(m_v - 1)) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Community Multiplicity & Overlap-Excess Audit (Python `0/0/0`, `fe7a41b12e7ba28c`):** exact-Q/integer verification.
