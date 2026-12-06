# formal-papers-2026: True vs Subjective Detection Probability in Optimal Search (Constructive Lean 4.36.0 Conservation)

- **Original Source:** Google DeepMind (formalizing Liang Hong), [github:google-deepmind/formal-papers-2026/2601.00350](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00350)
- **Date (UTC):** 2026-12-06T08:39:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e58a4b38f53e7883`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_opt_search_detprob.py`](src/verify_gdm_opt_search_detprob.py), [`lean/GdmOptSearchDetprob.lean`](lean/GdmOptSearchDetprob.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00350](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00350)) formalizes Liang Hong's uniformly optimal search plan detection probabilities in Lean 4.

## Our Verified Contribution

1. **Universal Bayesian Search-Plan Detection Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q True vs Subjective Detection Audit (Python `0/0/0`, `e58a4b38f53e7883`):** exact-Q/integer verification.
