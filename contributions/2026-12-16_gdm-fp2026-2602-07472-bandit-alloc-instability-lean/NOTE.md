# formal-papers-2026: Bandit Allocational Instability (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chen-Lu), [github:google-deepmind/formal-papers-2026/2602.07472](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07472)
- **Date (UTC):** 2026-12-16T14:21:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f51b9c46951f0918`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_bandit_alloc_instability.py`](src/verify_gdm_bandit_alloc_instability.py), [`lean/GdmBanditAllocInstability.lean`](lean/GdmBanditAllocInstability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07472](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07472)) formalizes Chen and Lu's bandit allocational instability in Lean 4.

## Our Verified Contribution

1. **Universal Exploration-Stability Regret Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Bandit Allocational Instability Audit (Python `0/0/0`, `f51b9c46951f0918`):** exact rational/integer audit.
