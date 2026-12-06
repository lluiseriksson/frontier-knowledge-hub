# Providing Accuracy Guarantees for the Fixed-Point Emulation of Matrix Multiplication: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Cole Brower, Peter Caday, John Gunnels, [arXiv:2611.19008](https://arxiv.org/abs/2611.19008)
- **Date (UTC):** 2026-12-06T05:26:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21ac9a0bec134106`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_providing_accuracy_guarant_19008.py`](src/verify_providing_accuracy_guarant_19008.py), [`lean/ProvidingAccuracyGuarant19008.lean`](lean/ProvidingAccuracyGuarant19008.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cole Brower, Peter Caday, John Gunnels ([arXiv:2611.19008](https://arxiv.org/abs/2611.19008), *Providing Accuracy Guarantees for the Fixed-Point Emulation of Matrix Multiplication*) present results in cs.MS.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `21ac9a0bec134106`):** exact rational/integer verification.
