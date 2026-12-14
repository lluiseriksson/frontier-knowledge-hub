# formal-papers-2026: Recursive Mutexes in Separation Logic (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Du-Mansky-Giarrusso), [github:google-deepmind/formal-papers-2026/2601.22557](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22557)
- **Date (UTC):** 2026-12-14T17:04:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32c58187cf3b1896`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_recursive_mutex_seplogic.py`](src/verify_gdm_recursive_mutex_seplogic.py), [`lean/GdmRecursiveMutexSeplogic.lean`](lean/GdmRecursiveMutexSeplogic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.22557](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22557)) formalizes Du, Mansky, and Giarrusso's recursive mutexes in separation logic in Lean 4.

## Our Verified Contribution

1. **Universal Reentrant-Ownership Resource Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Recursive Mutex Separation-Logic Audit (Python `0/0/0`, `32c58187cf3b1896`):** exact rational/integer audit.
