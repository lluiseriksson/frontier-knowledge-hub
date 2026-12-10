# formal-papers-2026: Finite-Sample Valid Permutation Inference under Multi-Way Clustering (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Guo-Toulis-Wang), [github:google-deepmind/formal-papers-2026/2601.08610](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08610)
- **Date (UTC):** 2026-12-10T01:59:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0779771e3226dcae`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_multiway_perm_inference.py`](src/verify_gdm_multiway_perm_inference.py), [`lean/GdmMultiwayPermInference.lean`](lean/GdmMultiwayPermInference.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08610](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08610)) formalizes Guo, Toulis, and Wang's finite-sample valid permutation inference under multi-way clustering in Lean 4.

## Our Verified Contribution

1. **Universal Group-Invariance Randomization Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Multi-Way Permutation Audit (Python `0/0/0`, `0779771e3226dcae`):** exact rational/integer audit.
