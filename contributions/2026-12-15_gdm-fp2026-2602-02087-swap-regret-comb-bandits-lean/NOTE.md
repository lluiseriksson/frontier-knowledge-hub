# formal-papers-2026: Efficient Swap Regret in Combinatorial Bandits (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kontogiannis-Pollatos-Mertikopoulos), [github:google-deepmind/formal-papers-2026/2602.02087](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02087)
- **Date (UTC):** 2026-12-15T04:35:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b6b05daba9a73b4`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_swap_regret_comb_bandits.py`](src/verify_gdm_swap_regret_comb_bandits.py), [`lean/GdmSwapRegretCombBandits.lean`](lean/GdmSwapRegretCombBandits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.02087](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02087)) formalizes Kontogiannis, Pollatos, and Mertikopoulos's efficient swap regret minimization in combinatorial bandits in Lean 4.

## Our Verified Contribution

1. **Universal Correlated-Equilibrium Regret Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Swap Regret Combinatorial Bandits Audit (Python `0/0/0`, `2b6b05daba9a73b4`):** exact rational/integer audit.
