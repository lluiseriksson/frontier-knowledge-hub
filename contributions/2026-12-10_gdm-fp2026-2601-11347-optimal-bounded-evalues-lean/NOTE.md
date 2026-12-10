# formal-papers-2026: Optimal e-values for testing the mean of a bounded random variable (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Arnold-Clerico), [github:google-deepmind/formal-papers-2026/2601.11347](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11347)
- **Date (UTC):** 2026-12-10T16:29:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`88cd37aa43de5261`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_optimal_bounded_evalues.py`](src/verify_gdm_optimal_bounded_evalues.py), [`lean/GdmOptimalBoundedEvalues.lean`](lean/GdmOptimalBoundedEvalues.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11347](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11347)) formalizes Arnold and Clerico's growth-rate optimal e-values against composite alternatives for bounded random variables in Lean 4.

## Our Verified Contribution

1. **Universal Composite-Null Martingale E-Process Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Optimal E-Values Audit (Python `0/0/0`, `88cd37aa43de5261`):** exact rational/integer audit.
