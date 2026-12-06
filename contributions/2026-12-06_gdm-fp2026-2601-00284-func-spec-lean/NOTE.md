# formal-papers-2026: Deep Learning Functional Time-Series Spectral Density (Constructive Lean 4.36.0 Error Split)

- **Original Source:** Google DeepMind (formalizing Mohammadi-Sarkar et al.), [github:google-deepmind/formal-papers-2026/2601.00284](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00284)
- **Date (UTC):** 2026-12-06T08:39:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4dd587da0cb286ae`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_func_spec_density.py`](src/verify_gdm_func_spec_density.py), [`lean/GdmFuncSpecDensity.lean`](lean/GdmFuncSpecDensity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00284](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00284)) formalizes deep learning spectral density estimation for large-domain functional time series in Lean 4.

## Our Verified Contribution

1. **Universal Operator-Periodogram Spectral Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Functional Eigenmode vs Tail Audit (Python `0/0/0`, `4dd587da0cb286ae`):** exact-Q/integer verification.
