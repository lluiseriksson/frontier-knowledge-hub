# formal-papers-2026: Online Selective Conformal Prediction with Asymmetric Rules (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Zheng-Jin), [github:google-deepmind/formal-papers-2026/2602.10018](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10018)
- **Date (UTC):** 2026-12-17T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc1880f4d33a25e7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_online_selective_conformal.py`](src/verify_gdm_online_selective_conformal.py), [`lean/GdmOnlineSelectiveConformal.lean`](lean/GdmOnlineSelectiveConformal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10018](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10018)) formalizes Zheng and Jin's online selective conformal prediction with asymmetric rules via permutation tests in Lean 4.

## Our Verified Contribution

1. **Universal Selective-Coverage Permutation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Online Selective Conformal Audit (Python `0/0/0`, `cc1880f4d33a25e7`):** exact rational/integer audit.
