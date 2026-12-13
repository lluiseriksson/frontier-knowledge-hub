# formal-papers-2026: n-Nacci Numbers, Partitions, and Binomial Products (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dusan Dragutinovic), [github:google-deepmind/formal-papers-2026/2601.17401](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17401)
- **Date (UTC):** 2026-12-13T19:10:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5afa56d57210579c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nnacci_partition_binom.py`](src/verify_gdm_nnacci_partition_binom.py), [`lean/GdmNnacciPartitionBinom.lean`](lean/GdmNnacciPartitionBinom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17401](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17401)) formalizes Dusan Dragutinovic's identity relating n-nacci numbers, partitions, and binomial products in Lean 4.

## Our Verified Contribution

1. **Universal n-Nacci Partition-Binomial Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q n-Nacci Partition-Binomial Audit (Python `0/0/0`, `5afa56d57210579c`):** exact rational/integer audit.
