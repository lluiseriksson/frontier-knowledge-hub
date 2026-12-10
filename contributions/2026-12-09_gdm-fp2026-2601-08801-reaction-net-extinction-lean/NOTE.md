# formal-papers-2026: Extinction in Reaction Network Models (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Agarwal-Craciun-Deshpande-Jin), [github:google-deepmind/formal-papers-2026/2601.08801](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08801)
- **Date (UTC):** 2026-12-10T01:59:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f92c48d14943d5e5`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_reaction_net_extinction.py`](src/verify_gdm_reaction_net_extinction.py), [`lean/GdmReactionNetExtinction.lean`](lean/GdmReactionNetExtinction.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08801](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08801)) formalizes Agarwal, Craciun, Deshpande, and Jin's extinction criteria in reaction network models in Lean 4.

## Our Verified Contribution

1. **Universal Stoichiometric Siphon Decay Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Reaction Network Extinction Audit (Python `0/0/0`, `f92c48d14943d5e5`):** exact rational/integer audit.
