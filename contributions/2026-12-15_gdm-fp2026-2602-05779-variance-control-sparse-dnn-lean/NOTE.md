# formal-papers-2026: Variance Control in Sparsely Activated DNNs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dent-Tanner), [github:google-deepmind/formal-papers-2026/2602.05779](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05779)
- **Date (UTC):** 2026-12-16T01:46:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0374d2c4fd486221`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_variance_control_sparse_dnn.py`](src/verify_gdm_variance_control_sparse_dnn.py), [`lean/GdmVarianceControlSparseDnn.lean`](lean/GdmVarianceControlSparseDnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05779](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05779)) formalizes Dent and Tanner's variance control for training stability of sparsely activated DNNs and CNNs in Lean 4.

## Our Verified Contribution

1. **Universal Signal-Propagation Variance Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Sparse DNN Variance Control Audit (Python `0/0/0`, `0374d2c4fd486221`):** exact rational/integer audit.
