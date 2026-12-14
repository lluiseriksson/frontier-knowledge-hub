# formal-papers-2026: PPI-SVRG Prediction-Powered Variance Reduction (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Ao-Chen-Liu), [github:google-deepmind/formal-papers-2026/2601.21470](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21470)
- **Date (UTC):** 2026-12-14T12:08:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2ff480c57c902aa7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ppi_svrg_semisup.py`](src/verify_gdm_ppi_svrg_semisup.py), [`lean/GdmPpiSvrgSemisup.lean`](lean/GdmPpiSvrgSemisup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.21470](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21470)) formalizes Ao, Chen, and Liu's PPI-SVRG semi-supervised optimization in Lean 4.

## Our Verified Contribution

1. **Universal Control-Variate PPI-SVRG Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q PPI-SVRG Semi-Supervised Audit (Python `0/0/0`, `2ff480c57c902aa7`):** exact rational/integer audit.
