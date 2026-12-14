# formal-papers-2026: Complex-Matrix Permanents & Double-Cover SPA Analysis (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Zhou-Vontobel), [github:google-deepmind/formal-papers-2026/2601.18232](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18232)
- **Date (UTC):** 2026-12-14T01:29:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d904bd16fb57b3ec`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_complex_permanent_spa.py`](src/verify_gdm_complex_permanent_spa.py), [`lean/GdmComplexPermanentSpa.lean`](lean/GdmComplexPermanentSpa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.18232](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18232)) formalizes Zhou and Vontobel's SPA-based approximations and double-cover analysis for complex-valued permanents in Lean 4.

## Our Verified Contribution

1. **Universal Bethe-Double-Cover Permanent Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Complex Permanent SPA Audit (Python `0/0/0`, `d904bd16fb57b3ec`):** exact rational/integer audit.
