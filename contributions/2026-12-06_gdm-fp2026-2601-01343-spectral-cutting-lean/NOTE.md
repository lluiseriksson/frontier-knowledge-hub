# formal-papers-2026: Spectral Cutting Curves Mode Detection (Constructive Lean 4.36.0 Variational Split)

- **Original Source:** Google DeepMind (formalizing Zhong-Li-Xu-Yuan et al.), [github:google-deepmind/formal-papers-2026/2601.01343](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01343)
- **Date (UTC):** 2026-12-06T15:58:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcd7036ff8cf1214`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_spectral_cutting_mode.py`](src/verify_gdm_spectral_cutting_mode.py), [`lean/GdmSpectralCuttingMode.lean`](lean/GdmSpectralCuttingMode.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01343](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01343)) formalizes Zhong et al.'s globally convergent variational mode number detection via spectral cutting curves in Lean 4.

## Our Verified Contribution

1. **Universal Lagrangian-Baseline Spectral Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Spectral Cutting Curve Audit (Python `0/0/0`, `dcd7036ff8cf1214`):** exact-Q/integer verification.
