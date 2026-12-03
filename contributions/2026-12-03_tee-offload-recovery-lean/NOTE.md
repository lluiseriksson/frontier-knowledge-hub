# Recovering Weights & Activations in TEE-Offloaded Models: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Permutation-Identifiability Equivalence Relation (Reflexivity, Symmetry & Transitivity)

- **Original Paper:** Guoxiao Liu, Menghui Zhang, Chunhuan Zhao, Jiejing Wen, [arXiv:2612.03695](https://arxiv.org/abs/2612.03695)
- **Date (UTC):** 2026-12-03T15:43:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0e821506b4bb69d`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_tee_offload_recovery.py`](src/verify_tee_offload_recovery.py), [`lean/TeeOffloadRecovery.lean`](lean/TeeOffloadRecovery.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guoxiao Liu, Menghui Zhang, Chunhuan Zhao, and Jiejing Wen ([arXiv:2612.03695](https://arxiv.org/abs/2612.03695), *Recovering Weights and Activations in TEE-Offloaded Models: Checkpoint Fitting and Replay Geometry*) show linked noiseless activation views across >= 3 epochs yield almost-sure recovery of activations and input keys up to a common permutation.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Permutation-Identifiability Equivalence Relation — Reflexivity, Symmetry & Transitivity (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves exact group-action equivalence of up-to-permutation activation recovery with zero axioms.
2. **Exact-Q `S_4` Row-Permutation Frobenius-Norm Invariance & Inverse-Recovery Audit (Python `0/0/0`):** checks exact norm preservation and recovery.
