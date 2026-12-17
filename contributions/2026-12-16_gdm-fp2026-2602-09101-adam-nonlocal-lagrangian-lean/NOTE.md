# formal-papers-2026: From Adam to Adam-Like Lagrangians (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Heredia), [github:google-deepmind/formal-papers-2026/2602.09101](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09101)
- **Date (UTC):** 2026-12-17T00:31:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`72ef4ab6e3235a64`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_adam_nonlocal_lagrangian.py`](src/verify_gdm_adam_nonlocal_lagrangian.py), [`lean/GdmAdamNonlocalLagrangian.lean`](lean/GdmAdamNonlocalLagrangian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.09101](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09101)) formalizes Heredia's second-order nonlocal dynamics for Adam-like Lagrangians in Lean 4.

## Our Verified Contribution

1. **Universal Nonlocal-Lagrangian Dissipation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Adam Nonlocal Lagrangian Audit (Python `0/0/0`, `72ef4ab6e3235a64`):** exact rational/integer audit.
