# Explicit higher local charges in the spin-1 Takhtajan--Babujian chain: Density-gauge dependence of fixed-boundary MPO complexity: Constructive Lean 4 Universal MPO Gauge-Compression Savings proving choosing an optimal local-charge density gauge reducing MPO bond dimension from `chiRaw` to `1 <= chiOpt` (`chiOpt < chiRaw`) saves `chiRaw - chiOpt` virtual states with `1 ≤ chiRaw - chiOpt`, `chiRaw - chiOpt < chiRaw`, and `(chiRaw - chiOpt) + chiOpt = chiRaw`.

- **Original Paper:** Ruixin Zhou, Boliang Yu, [arXiv:2611.39780](https://arxiv.org/abs/2611.39780)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76dfa4b57897cf00`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spin1_tb_mpo.py`](src/verify_spin1_tb_mpo.py), [`lean/Spin1TbMpo.lean`](lean/Spin1TbMpo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruixin Zhou, Boliang Yu ([arXiv:2611.39780](https://arxiv.org/abs/2611.39780), *Explicit higher local charges in the spin-1 Takhtajan--Babujian chain: Density-gauge dependence of fixed-boundary MPO complexity*) study Explicit higher local charges in the spin-1 Takhtajan--Babujian chain: Density-gauge dependence of fixed-boundary MPO complexity.

## Our Verified Contribution

1. **Universal MPO Gauge-Compression Savings proving choosing an optimal local-charge density gauge reducing MPO bond dimension from `chiRaw` to `1 <= chiOpt` (`chiOpt < chiRaw`) saves `chiRaw - chiOpt` virtual states with `1 ≤ chiRaw - chiOpt`, `chiRaw - chiOpt < chiRaw`, and `(chiRaw - chiOpt) + chiOpt = chiRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spin-1 Takhtajan-Babujian Density-Gauge MPO Bond-Dimension Savings) (Python `0/0/0`, `76dfa4b57897cf00`):** exact-Q/integer verification.
