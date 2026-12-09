# formal-papers-2026: Constrained Density Estimation via Optimal Transport (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Yinan Hu & Esteban G. Tabak), [github:google-deepmind/formal-papers-2026/2601.06830](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06830)
- **Date (UTC):** 2026-12-09T04:10:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`69db2f2a86741f26`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ot_density_estim.py`](src/verify_gdm_ot_density_estim.py), [`lean/GdmOtDensityEstim.lean`](lean/GdmOtDensityEstim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06830](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06830)) formalizes Yinan Hu and Esteban G. Tabak's optimal-transport constrained density estimation in Lean 4.

## Our Verified Contribution

1. **Universal Wasserstein Dual-Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q OT Density Estimation Audit (Python `0/0/0`, `69db2f2a86741f26`):** exact-Q/integer verification.
