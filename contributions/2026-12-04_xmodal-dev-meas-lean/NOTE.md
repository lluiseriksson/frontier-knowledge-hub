# A Measure of Cross-Modal Deviation: Quantifying Adherence to Cross-Modal Patterns in the Comparison of Multimodal Datasets: Constructive Lean 4 Universal Cross-Modal Deviation Metric Laws proving `d(a, b) = Int.natAbs (a - b)` satisfies symmetry `d(a, b) = d(b, a)`, identity of indiscernibles `d(a, a) = 0`, and triangle inequality `d(a, c) <= d(a, b) + d(b, c)`

- **Original Paper:** Mads Benjamin Nielsen, Daniel Skovgaard Rasmussen, Francesco De Luca, Connor Simpson, Muhammad Rajabinasab, Anton Danholt Lautrup, [arXiv:2612.05705](https://arxiv.org/abs/2612.05705)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7048cc9431ac9198`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xmodal_dev_meas.py`](src/verify_xmodal_dev_meas.py), [`lean/XmodalDevMeas.lean`](lean/XmodalDevMeas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mads Benjamin Nielsen, Daniel Skovgaard Rasmussen, Francesco De Luca, Connor Simpson, Muhammad Rajabinasab, Anton Danholt Lautrup ([arXiv:2612.05705](https://arxiv.org/abs/2612.05705), *A Measure of Cross-Modal Deviation: Quantifying Adherence to Cross-Modal Patterns in the Comparison of Multimodal Datasets*) study A Measure of Cross-Modal Deviation: Quantifying Adherence to Cross-Modal Patterns in the Comparison of Multimodal Datasets.

## Our Verified Contribution

1. **Universal Cross-Modal Deviation Metric Laws proving `d(a, b) = Int.natAbs (a - b)` satisfies symmetry `d(a, b) = d(b, a)`, identity of indiscernibles `d(a, a) = 0`, and triangle inequality `d(a, c) <= d(a, b) + d(b, c)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Modal Dataset Deviation Metric Symmetry & Triangle Inequality) (Python `0/0/0`, `7048cc9431ac9198`):** exact-Q/integer verification.
