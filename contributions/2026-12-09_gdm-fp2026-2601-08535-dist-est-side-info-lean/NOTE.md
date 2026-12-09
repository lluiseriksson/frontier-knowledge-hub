# formal-papers-2026: Distribution Estimation with Side Information (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Balasundaram-Thangaraj), [github:google-deepmind/formal-papers-2026/2601.08535](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08535)
- **Date (UTC):** 2026-12-09T22:20:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2a555d670317ac1`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dist_est_side_info.py`](src/verify_gdm_dist_est_side_info.py), [`lean/GdmDistEstSideInfo.lean`](lean/GdmDistEstSideInfo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08535](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08535)) formalizes Balasundaram and Thangaraj's distribution estimation with side information in Lean 4.

## Our Verified Contribution

1. **Universal Rate-Distortion Sample Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Side-Info Distribution Audit (Python `0/0/0`, `e2a555d670317ac1`):** exact rational/integer audit.
