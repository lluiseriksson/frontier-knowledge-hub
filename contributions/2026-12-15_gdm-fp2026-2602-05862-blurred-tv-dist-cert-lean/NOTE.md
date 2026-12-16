# formal-papers-2026: Distribution-Free Blurred Total Variation Certificate (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Hore-Barber), [github:google-deepmind/formal-papers-2026/2602.05862](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05862)
- **Date (UTC):** 2026-12-16T01:46:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6cbe25548a6d457b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_blurred_tv_dist_cert.py`](src/verify_gdm_blurred_tv_dist_cert.py), [`lean/GdmBlurredTvDistCert.lean`](lean/GdmBlurredTvDistCert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05862](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05862)) formalizes Hore and Barber's distribution-free certificate of similarity with blurred total variation distance in Lean 4.

## Our Verified Contribution

1. **Universal Blurred-TV Certificate Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Blurred Total Variation Certificate Audit (Python `0/0/0`, `6cbe25548a6d457b`):** exact rational/integer audit.
