# formal-papers-2026: Secret Sharing with Additive Access Structures from Correlated RVs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Miller-Chou), [github:google-deepmind/formal-papers-2026/2601.09640](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09640)
- **Date (UTC):** 2026-12-10T05:17:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b1ec0f3ea8598c09`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_additive_secret_sharing.py`](src/verify_gdm_additive_secret_sharing.py), [`lean/GdmAdditiveSecretSharing.lean`](lean/GdmAdditiveSecretSharing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.09640](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09640)) formalizes David Miller and Remi A. Chou's additive-access secret sharing from correlated random variables in Lean 4.

## Our Verified Contribution

1. **Universal Wiretap-Access Entropy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Additive Secret-Sharing Audit (Python `0/0/0`, `b1ec0f3ea8598c09`):** exact rational/integer audit.
