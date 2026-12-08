# formal-papers-2026: Generalized Derivative Iterative Algorithms (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Flavio Barbosa & Fernando Nogueira), [github:google-deepmind/formal-papers-2026/2601.06146](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06146)
- **Date (UTC):** 2026-12-08T07:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`85252d0a9bbc0eff`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gen_deriv_iter.py`](src/verify_gdm_gen_deriv_iter.py), [`lean/GdmGenDerivIter.lean`](lean/GdmGenDerivIter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06146](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06146)) formalizes Flavio Barbosa and Fernando Nogueira's generalized derivative iterative algorithms in Lean 4.

## Our Verified Contribution

1. **Universal Operator Step-Contraction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Generalized Derivative Iteration Audit (Python `0/0/0`, `85252d0a9bbc0eff`):** exact-Q/integer verification.
