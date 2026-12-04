# Adapting Foundation Models for Lesion-Aware Retrieval in 3D Neuroimaging: Constructive Lean 4 Universal top-K retrieval count conservation proving lesion-matched plus non-matched retrieved scans (`nRel + nIrrel = K`) bounds precision numerator (`nRel <= K`) and uniquely fixes false retrievals (`nIrrel = K - nRel`)

- **Original Paper:** Simon Lécluse, Matthis Maillard, Théo Estienne, Pietro Gori, Isabelle Bloch, [arXiv:2612.02201](https://arxiv.org/abs/2612.02201)
- **Date (UTC):** 2026-12-04T09:44:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`78b46ed2ec9d362b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neuro_lesion_retr.py`](src/verify_neuro_lesion_retr.py), [`lean/NeuroLesionRetr.lean`](lean/NeuroLesionRetr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simon Lécluse, Matthis Maillard, Théo Estienne, Pietro Gori, Isabelle Bloch ([arXiv:2612.02201](https://arxiv.org/abs/2612.02201), *Adapting Foundation Models for Lesion-Aware Retrieval in 3D Neuroimaging*) study Adapting Foundation Models for Lesion-Aware Retrieval in 3D Neuroimaging.

## Our Verified Contribution

1. **Universal top-K retrieval count conservation proving lesion-matched plus non-matched retrieved scans (`nRel + nIrrel = K`) bounds precision numerator (`nRel <= K`) and uniquely fixes false retrievals (`nIrrel = K - nRel`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Neuroimaging Lesion-Aware Top-K Retrieval Precision Partition) (Python `0/0/0`, `78b46ed2ec9d362b`):** exact-Q/integer verification.
