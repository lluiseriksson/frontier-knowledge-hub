# Interpretability in Quantum Machine Learning: Constructive Lean 4 Universal Sparse Feature-Attribution Split proving isolating `1 <= kSal < nFeat` interpretable Pauli observables leaves `1 <= nFeat - kSal ∧ nFeat - kSal < nFeat` pruned observables conserving `kSal + (nFeat - kSal) = nFeat`.

- **Original Paper:** Michael Montgomery, Sonika Johri, [arXiv:2612.06245](https://arxiv.org/abs/2612.06245)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`103814543b9710ab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qml_interp_map.py`](src/verify_qml_interp_map.py), [`lean/QmlInterpMap.lean`](lean/QmlInterpMap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael Montgomery, Sonika Johri ([arXiv:2612.06245](https://arxiv.org/abs/2612.06245), *Interpretability in Quantum Machine Learning*) study Interpretability in Quantum Machine Learning.

## Our Verified Contribution

1. **Universal Sparse Feature-Attribution Split proving isolating `1 <= kSal < nFeat` interpretable Pauli observables leaves `1 <= nFeat - kSal ∧ nFeat - kSal < nFeat` pruned observables conserving `kSal + (nFeat - kSal) = nFeat`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Machine Learning Salient-Observable Attribution Partition) (Python `0/0/0`, `103814543b9710ab`):** exact-Q/integer verification.
