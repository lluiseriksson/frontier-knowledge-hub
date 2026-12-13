# formal-papers-2026: Overpartitions with Repeated Smallest Non-Overlined Part (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Malik-Sarma), [github:google-deepmind/formal-papers-2026/2601.15601](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15601)
- **Date (UTC):** 2026-12-13T09:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0411d05863ecdf4c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_overpartitions_smallest.py`](src/verify_gdm_overpartitions_smallest.py), [`lean/GdmOverpartitionsSmallest.lean`](lean/GdmOverpartitionsSmallest.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15601](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15601)) formalizes Malik and Sarma's overpartition generating identities in Lean 4.

## Our Verified Contribution

1. **Universal Overpartition-Rank Generating Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Overpartitions Smallest-Part Audit (Python `0/0/0`, `0411d05863ecdf4c`):** exact rational/integer audit.
