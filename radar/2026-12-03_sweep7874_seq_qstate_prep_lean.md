# Sweep #7874 — An Efficient Sequential Algorithm for Structured Quantum State Preparation: Constructive Lean 4 Universal Dense-to-Sparse Prep Reduction proving worst-case generic state-prep CNOT envelope `cMax` separated into sequential structured-amplitude circuit `1 <= cSeq` and sparsity/symmetry pruned gates `1 <= cPrune` (`cSeq + cPrune = cMax`) satisfies `2 <= cMax`, `cSeq < cMax`, and `cMax - cSeq = cPrune`. (`arXiv:2611.41790`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Alok Shukla ([arXiv:2611.41790](https://arxiv.org/abs/2611.41790))
- **Contribution:** `contributions/2026-12-04_seq-qstate-prep-lean` (#7606)
- **Verification:** Python `0/0/0` (`367bea79822b581a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Dense-to-Sparse Prep Reduction proving worst-case generic state-prep CNOT envelope `cMax` separated into sequential structured-amplitude circuit `1 <= cSeq` and sparsity/symmetry pruned gates `1 <= cPrune` (`cSeq + cPrune = cMax`) satisfies `2 <= cMax`, `cSeq < cMax`, and `cMax - cSeq = cPrune`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sequential Structured Quantum State Preparation CNOT Cost Partition) (`0/0/0`):** exact arithmetic audit (`367bea79822b581a`).
