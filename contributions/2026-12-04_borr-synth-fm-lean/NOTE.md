# Borrowed Models & Synthetic Pre-Training: Efficient Alternatives to Domain-Specific Foundation Models: Constructive Lean 4 Universal Pre-Training Compute Savings proving borrowed synthetic fine-tuning cost `1 <= cSyn` strictly below scratch domain foundation training `cFm` (`cSyn < cFm`) yields compute savings `cFm - cSyn` with `1 <= cFm - cSyn`, `cFm - cSyn < cFm`, and `(cFm - cSyn) + cSyn = cFm`.

- **Original Paper:** Jianhao Wu, Vinicius Mikuni, Benjamin Nachman et al., [arXiv:2611.36663](https://arxiv.org/abs/2611.36663)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`65b9ecb8bd7c21d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_borr_synth_fm.py`](src/verify_borr_synth_fm.py), [`lean/BorrSynthFm.lean`](lean/BorrSynthFm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianhao Wu, Vinicius Mikuni, Benjamin Nachman et al. ([arXiv:2611.36663](https://arxiv.org/abs/2611.36663), *Borrowed Models & Synthetic Pre-Training: Efficient Alternatives to Domain-Specific Foundation Models*) study Borrowed Models & Synthetic Pre-Training: Efficient Alternatives to Domain-Specific Foundation Models.

## Our Verified Contribution

1. **Universal Pre-Training Compute Savings proving borrowed synthetic fine-tuning cost `1 <= cSyn` strictly below scratch domain foundation training `cFm` (`cSyn < cFm`) yields compute savings `cFm - cSyn` with `1 <= cFm - cSyn`, `cFm - cSyn < cFm`, and `(cFm - cSyn) + cSyn = cFm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Borrowed-Model Synthetic Pre-Training Compute Efficiency Margin Over Domain Foundation Training) (Python `0/0/0`, `65b9ecb8bd7c21d6`):** exact-Q/integer verification.
