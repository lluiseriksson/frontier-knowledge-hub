# formal-papers-2026: RL with Function Approximation for Non-Markov Processes (Constructive Lean 4.36.0 Bellman Error Split)

- **Original Source:** Google DeepMind (formalizing Ali Devran Kara), [github:google-deepmind/formal-papers-2026/2601.00151](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00151)
- **Date (UTC):** 2026-12-06T05:26:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4c46d28d09a4d47`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nonmarkov_rl_fn.py`](src/verify_gdm_nonmarkov_rl_fn.py), [`lean/GdmNonmarkovRlFn.lean`](lean/GdmNonmarkovRlFn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00151](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00151)) formalizes Ali Devran Kara's finite-history function approximation bounds for non-Markov RL in Lean 4.

## Our Verified Contribution

1. **Universal Finite-History Bellman Approximation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Non-Markov Truncation Bias Audit (Python `0/0/0`, `a4c46d28d09a4d47`):** exact-Q/integer verification.
