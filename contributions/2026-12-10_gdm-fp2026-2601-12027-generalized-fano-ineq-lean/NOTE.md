# formal-papers-2026: Generalizing the Fano inequality further (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bongole-Oechtering et al.), [github:google-deepmind/formal-papers-2026/2601.12027](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12027)
- **Date (UTC):** 2026-12-11T04:41:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db595e23cfe4cc4f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_generalized_fano_ineq.py`](src/verify_gdm_generalized_fano_ineq.py), [`lean/GdmGeneralizedFanoIneq.lean`](lean/GdmGeneralizedFanoIneq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12027](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12027)) formalizes Bongole, Oechtering et al.'s strengthened generalized Fano information-theoretic converse inequalities in Lean 4.

## Our Verified Contribution

1. **Universal Conditional-Entropy Equivocation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Generalized Fano Audit (Python `0/0/0`, `db595e23cfe4cc4f`):** exact rational/integer audit.
