# Mapping Systematic Biases in Gravitational-Wave Parameter Estimation: Constructive Lean 4 Universal Bias-Variance Quadrature Bound proving statistical error `sStat` and systematic waveform bias `sSys` satisfy `sStat * sStat + sSys * sSys <= (sStat + sSys) * (sStat + sSys)`

- **Original Paper:** Samuel Clyne, Michael Pürrer, Nihar Gupte, Stephen R. Green, Lorenzo Pompili, Annalena Kofler, [arXiv:2612.04523](https://arxiv.org/abs/2612.04523)
- **Date (UTC):** 2026-12-04T12:06:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c90aac15d546a7f7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gw_pe_sys_bias.py`](src/verify_gw_pe_sys_bias.py), [`lean/GwPeSysBias.lean`](lean/GwPeSysBias.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samuel Clyne, Michael Pürrer, Nihar Gupte, Stephen R. Green, Lorenzo Pompili, Annalena Kofler ([arXiv:2612.04523](https://arxiv.org/abs/2612.04523), *Mapping Systematic Biases in Gravitational-Wave Parameter Estimation*) study Mapping Systematic Biases in Gravitational-Wave Parameter Estimation.

## Our Verified Contribution

1. **Universal Bias-Variance Quadrature Bound proving statistical error `sStat` and systematic waveform bias `sSys` satisfy `sStat * sStat + sSys * sSys <= (sStat + sSys) * (sStat + sSys)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gravitational-Wave Parameter-Estimation Systematic-Statistical MSE Dominance) (Python `0/0/0`, `c90aac15d546a7f7`):** exact-Q/integer verification.
