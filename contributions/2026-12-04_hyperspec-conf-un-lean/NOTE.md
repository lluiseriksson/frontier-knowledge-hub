# Diagnosing Classification Uncertainty of Hyperspectral Land-Cover Maps with Conformal Prediction and Spectral Unmixing: Constructive Lean 4 Universal Conformal-Set Pruning Accounting proving prediction-set cardinality `cSet <= nClass` obeys `cSet + (nClass - cSet) = nClass`, collapsing to uninformative full-class uncertainty iff excluded classes vanish (`nClass - cSet = 0`)

- **Original Paper:** Lina Jarboui, Daniele Picone, [arXiv:2612.06068](https://arxiv.org/abs/2612.06068)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9a88dbf359aa094`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hyperspec_conf_un.py`](src/verify_hyperspec_conf_un.py), [`lean/HyperspecConfUn.lean`](lean/HyperspecConfUn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lina Jarboui, Daniele Picone ([arXiv:2612.06068](https://arxiv.org/abs/2612.06068), *Diagnosing Classification Uncertainty of Hyperspectral Land-Cover Maps with Conformal Prediction and Spectral Unmixing*) study Diagnosing Classification Uncertainty of Hyperspectral Land-Cover Maps with Conformal Prediction and Spectral Unmixing.

## Our Verified Contribution

1. **Universal Conformal-Set Pruning Accounting proving prediction-set cardinality `cSet <= nClass` obeys `cSet + (nClass - cSet) = nClass`, collapsing to uninformative full-class uncertainty iff excluded classes vanish (`nClass - cSet = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hyperspectral Conformal-Prediction Set-Size Efficiency Law) (Python `0/0/0`, `b9a88dbf359aa094`):** exact-Q/integer verification.
