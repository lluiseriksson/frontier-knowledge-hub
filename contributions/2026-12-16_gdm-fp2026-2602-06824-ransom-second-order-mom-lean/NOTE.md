# formal-papers-2026: RanSOM Second-Order Momentum with Randomized Scaling (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chayti-Fakhouri), [github:google-deepmind/formal-papers-2026/2602.06824](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06824)
- **Date (UTC):** 2026-12-16T09:24:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3963722f792cb56e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ransom_second_order_mom.py`](src/verify_gdm_ransom_second_order_mom.py), [`lean/GdmRansomSecondOrderMom.lean`](lean/GdmRansomSecondOrderMom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06824](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06824)) formalizes Chayti and Fakhouri's RanSOM second-order momentum with randomized scaling in Lean 4.

## Our Verified Contribution

1. **Universal Stochastic-Curvature Momentum Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q RanSOM Second-Order Momentum Audit (Python `0/0/0`, `3963722f792cb56e`):** exact rational/integer audit.
