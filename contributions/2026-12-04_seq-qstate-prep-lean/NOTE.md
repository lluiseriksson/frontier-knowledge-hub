# An Efficient Sequential Algorithm for Structured Quantum State Preparation: Constructive Lean 4 Universal Dense-to-Sparse Prep Reduction proving worst-case generic state-prep CNOT envelope `cMax` separated into sequential structured-amplitude circuit `1 <= cSeq` and sparsity/symmetry pruned gates `1 <= cPrune` (`cSeq + cPrune = cMax`) satisfies `2 <= cMax`, `cSeq < cMax`, and `cMax - cSeq = cPrune`.

- **Original Paper:** Alok Shukla, [arXiv:2611.41790](https://arxiv.org/abs/2611.41790)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`367bea79822b581a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seq_qstate_prep.py`](src/verify_seq_qstate_prep.py), [`lean/SeqQstatePrep.lean`](lean/SeqQstatePrep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alok Shukla ([arXiv:2611.41790](https://arxiv.org/abs/2611.41790), *An Efficient Sequential Algorithm for Structured Quantum State Preparation*) study An Efficient Sequential Algorithm for Structured Quantum State Preparation.

## Our Verified Contribution

1. **Universal Dense-to-Sparse Prep Reduction proving worst-case generic state-prep CNOT envelope `cMax` separated into sequential structured-amplitude circuit `1 <= cSeq` and sparsity/symmetry pruned gates `1 <= cPrune` (`cSeq + cPrune = cMax`) satisfies `2 <= cMax`, `cSeq < cMax`, and `cMax - cSeq = cPrune`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sequential Structured Quantum State Preparation CNOT Cost Partition) (Python `0/0/0`, `367bea79822b581a`):** exact-Q/integer verification.
