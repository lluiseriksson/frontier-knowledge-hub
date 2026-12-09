# formal-papers-2026: Beta Distribution and Associated Stirling Numbers of the Second Kind (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gismatullin-Tardivel), [github:google-deepmind/formal-papers-2026/2601.08453](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08453)
- **Date (UTC):** 2026-12-09T22:20:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c721f1c047357f1a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_beta_stirling_second.py`](src/verify_gdm_beta_stirling_second.py), [`lean/GdmBetaStirlingSecond.lean`](lean/GdmBetaStirlingSecond.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08453](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08453)) formalizes Gismatullin and Tardivel's beta distribution associated Stirling numbers of the second kind in Lean 4.

## Our Verified Contribution

1. **Universal Stirling-Moment Partition Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Beta-Stirling Moment Audit (Python `0/0/0`, `c721f1c047357f1a`):** exact rational/integer audit.
