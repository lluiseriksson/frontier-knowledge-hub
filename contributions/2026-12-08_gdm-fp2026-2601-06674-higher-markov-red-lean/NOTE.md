# formal-papers-2026: Reduction and Classification of Higher-Order Markov Chains (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gallesco-Oliveira-Takahashi), [github:google-deepmind/formal-papers-2026/2601.06674](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06674)
- **Date (UTC):** 2026-12-08T18:56:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f322354981473e6d`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_higher_markov_red.py`](src/verify_gdm_higher_markov_red.py), [`lean/GdmHigherMarkovRed.lean`](lean/GdmHigherMarkovRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06674](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06674)) formalizes Gallesco, Oliveira, and Takahashi's reduction and classification of higher-order Markov chains in Lean 4.

## Our Verified Contribution

1. **Universal Transition-Memory Factorization Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Higher-Order Markov Reduction Audit (Python `0/0/0`, `f322354981473e6d`):** exact-Q/integer verification.
