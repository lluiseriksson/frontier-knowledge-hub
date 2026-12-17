# formal-papers-2026: Tensor CUR Decomposition Under Linear-Map Tensor Multiplication (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Lopez-Moreno-Lee-Kim), [github:google-deepmind/formal-papers-2026/2602.09539](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09539)
- **Date (UTC):** 2026-12-17T03:37:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4b6d736947bf5ebd`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_tensor_cur_lmap.py`](src/verify_gdm_tensor_cur_lmap.py), [`lean/GdmTensorCurLmap.lean`](lean/GdmTensorCurLmap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.09539](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09539)) formalizes Lopez-Moreno, Lee, and Kim's tensor CUR decomposition under linear-map-based tensor-tensor multiplication in Lean 4.

## Our Verified Contribution

1. **Universal Transform-Domain Tensor-CUR Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Tensor CUR Decomposition Audit (Python `0/0/0`, `4b6d736947bf5ebd`):** exact rational/integer audit.
