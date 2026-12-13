# formal-papers-2026: Beyond Wald's Equation and Optional Sampling (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Klass-de la Pena), [github:google-deepmind/formal-papers-2026/2601.17175](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17175)
- **Date (UTC):** 2026-12-13T19:10:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71f9263a44e6ed5b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_beyond_wald_optional.py`](src/verify_gdm_beyond_wald_optional.py), [`lean/GdmBeyondWaldOptional.lean`](lean/GdmBeyondWaldOptional.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17175](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17175)) formalizes Klass and de la Pena's extensions of Wald's equation and optional sampling in Lean 4.

## Our Verified Contribution

1. **Universal Stopping-Time Martingale Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Wald Optional-Sampling Audit (Python `0/0/0`, `71f9263a44e6ed5b`):** exact rational/integer audit.
