# Language Model Circuits Use Fewer Neurons at Higher Learning Rates: Constructive Lean 4 Universal Circuit-Neuron Reduction Bound proving that when higher-LR training shrinks active circuit neurons by `saved >= 1` (`nHi + saved = nLo <= dMlp`), dormant/prunable MLP neurons strictly grow `dMlp - nLo < dMlp - nHi`

- **Original Paper:** Marcos Hernanz, [arXiv:2612.05505](https://arxiv.org/abs/2612.05505)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d65836dad1515ac6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lm_circ_high_lr.py`](src/verify_lm_circ_high_lr.py), [`lean/LmCircHighLr.lean`](lean/LmCircHighLr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marcos Hernanz ([arXiv:2612.05505](https://arxiv.org/abs/2612.05505), *Language Model Circuits Use Fewer Neurons at Higher Learning Rates*) study Language Model Circuits Use Fewer Neurons at Higher Learning Rates.

## Our Verified Contribution

1. **Universal Circuit-Neuron Reduction Bound proving that when higher-LR training shrinks active circuit neurons by `saved >= 1` (`nHi + saved = nLo <= dMlp`), dormant/prunable MLP neurons strictly grow `dMlp - nLo < dMlp - nHi` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Language-Model Circuit Sparsification Under Higher Learning Rates) (Python `0/0/0`, `d65836dad1515ac6`):** exact-Q/integer verification.
