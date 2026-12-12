# formal-papers-2026: Monotonicity of Pairs of Operators and Generalized Inertial Proximal Method (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Le-Mazgouri et al.), [github:google-deepmind/formal-papers-2026/2601.12738](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12738)
- **Date (UTC):** 2026-12-12T22:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d396e4f7d2f059c1`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_op_pair_inertial_prox.py`](src/verify_gdm_op_pair_inertial_prox.py), [`lean/GdmOpPairInertialProx.lean`](lean/GdmOpPairInertialProx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12738](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12738)) formalizes Le, Mazgouri et al.'s operator-pair monotonicity and generalized inertial proximal convergence in Lean 4.

## Our Verified Contribution

1. **Universal Fejer-Monotone Inertial Resolvent Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Operator-Pair Inertial Proximal Audit (Python `0/0/0`, `d396e4f7d2f059c1`):** exact rational/integer audit.
