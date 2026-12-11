# formal-papers-2026: Complexity of Model Checking Second-Order Hyperproperties (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Finkbeiner-Frenkel et al.), [github:google-deepmind/formal-papers-2026/2601.12361](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12361)
- **Date (UTC):** 2026-12-11T09:38:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcaaf84759f38cf5`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_so_hyperprop_complexity.py`](src/verify_gdm_so_hyperprop_complexity.py), [`lean/GdmSoHyperpropComplexity.lean`](lean/GdmSoHyperpropComplexity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12361](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12361)) formalizes Finkbeiner, Frenkel et al.'s complexity hierarchy for second-order hyperproperty model checking on finite structures in Lean 4.

## Our Verified Contribution

1. **Universal Alternation-Hierarchy Model-Checking Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Second-Order Hyperproperty Audit (Python `0/0/0`, `dcaaf84759f38cf5`):** exact rational/integer audit.
