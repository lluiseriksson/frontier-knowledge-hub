# formal-papers-2026: Exact Uncertainty Propagation in Multi-Layer Perceptrons (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Thompson-McCrory), [github:google-deepmind/formal-papers-2026/2601.16830](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16830)
- **Date (UTC):** 2026-12-13T14:07:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6d811021992ee680`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_mlp_uncertainty_exact.py`](src/verify_gdm_mlp_uncertainty_exact.py), [`lean/GdmMlpUncertaintyExact.lean`](lean/GdmMlpUncertaintyExact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16830](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16830)) formalizes Thompson and McCrory's exact analytical uncertainty propagation in trained MLPs in Lean 4.

## Our Verified Contribution

1. **Universal Moment-Propagation Layer Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q MLP Uncertainty Propagation Audit (Python `0/0/0`, `6d811021992ee680`):** exact rational/integer audit.
