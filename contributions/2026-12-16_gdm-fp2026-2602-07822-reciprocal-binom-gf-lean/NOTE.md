# formal-papers-2026: Generating Functions for Reciprocal Binomial Coefficients (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kruchinin-Kruchinin), [github:google-deepmind/formal-papers-2026/2602.07822](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07822)
- **Date (UTC):** 2026-12-16T16:50:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`43233c162ddcf6dd`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_reciprocal_binom_gf.py`](src/verify_gdm_reciprocal_binom_gf.py), [`lean/GdmReciprocalBinomGf.lean`](lean/GdmReciprocalBinomGf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07822](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07822)) formalizes Kruchinin and Kruchinin's family of generating functions for reciprocal binomial coefficients in Lean 4.

## Our Verified Contribution

1. **Universal Reciprocal-Binomial Series Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Reciprocal Binomial GF Audit (Python `0/0/0`, `43233c162ddcf6dd`):** exact rational/integer audit.
