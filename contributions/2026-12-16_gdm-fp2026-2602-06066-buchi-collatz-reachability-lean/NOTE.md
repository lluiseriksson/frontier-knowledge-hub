# formal-papers-2026: Non-Definability of Reachability in Buchi Arithmetic (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dhiman-Pandey), [github:google-deepmind/formal-papers-2026/2602.06066](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06066)
- **Date (UTC):** 2026-12-16T04:29:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`120014d4e04a1431`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_buchi_collatz_reachability.py`](src/verify_gdm_buchi_collatz_reachability.py), [`lean/GdmBuchiCollatzReachability.lean`](lean/GdmBuchiCollatzReachability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06066](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06066)) formalizes Dhiman and Pandey's non-definability of reachability in Buchi arithmetic for generalized Collatz maps in Lean 4.

## Our Verified Contribution

1. **Universal Automatic-Structure Definability Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Buchi Collatz Reachability Audit (Python `0/0/0`, `120014d4e04a1431`):** exact rational/integer audit.
