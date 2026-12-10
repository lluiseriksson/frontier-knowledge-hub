# formal-papers-2026: Dobrushin Coefficients of Private Mechanisms Beyond LDP (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Grosse-Saeidian-Oechtering-Skoglund), [github:google-deepmind/formal-papers-2026/2601.09498](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09498)
- **Date (UTC):** 2026-12-10T03:36:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aeaa8cbffa3ad0e0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dobrushin_privacy.py`](src/verify_gdm_dobrushin_privacy.py), [`lean/GdmDobrushinPrivacy.lean`](lean/GdmDobrushinPrivacy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.09498](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09498)) formalizes Dobrushin contraction coefficients of private mechanisms beyond local differential privacy in Lean 4.

## Our Verified Contribution

1. **Universal Markov-Contraction Privacy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Dobrushin Privacy Audit (Python `0/0/0`, `aeaa8cbffa3ad0e0`):** exact rational/integer audit.
