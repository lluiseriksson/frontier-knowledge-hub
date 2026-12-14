# formal-papers-2026: Adaptive Dynamics of Alternating Prisoner's Dilemma with Memory N (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Balabanova-Duong-Hilbe), [github:google-deepmind/formal-papers-2026/2601.18671](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18671)
- **Date (UTC):** 2026-12-14T02:56:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2387732e0fcda2a6`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_alt_pd_memory_n.py`](src/verify_gdm_alt_pd_memory_n.py), [`lean/GdmAltPdMemoryN.lean`](lean/GdmAltPdMemoryN.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.18671](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18671)) formalizes Balabanova, Duong, and Hilbe's adaptive dynamics of memory-N alternating Prisoner's Dilemma in Lean 4.

## Our Verified Contribution

1. **Universal Memory-N Cooperation-Payoff Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Alternating PD Memory-N Audit (Python `0/0/0`, `2387732e0fcda2a6`):** exact rational/integer audit.
