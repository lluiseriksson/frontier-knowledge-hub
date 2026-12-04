# Resource Count Restores the Heisenberg Limit in Quantum Metrology: Constructive Lean 4 Universal resource-accounting monotonicity proving accounting for positive ancillary/control resources (`nProbe + nAnc = nTot`) yields `nProbe * nProbe <= nTot * nTot`, preventing apparent super-Heisenberg inflation

- **Original Paper:** Haojie Wang, Shuheng Liu, Ningxin Kong, Shaowei Du, Yu Xiang, Valerio Scarani, [arXiv:2612.01666](https://arxiv.org/abs/2612.01666)
- **Date (UTC):** 2026-12-04T07:17:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a7af33e6d4b36fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_res_cnt_heisen.py`](src/verify_res_cnt_heisen.py), [`lean/ResCntHeisen.lean`](lean/ResCntHeisen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haojie Wang, Shuheng Liu, Ningxin Kong, Shaowei Du, Yu Xiang, Valerio Scarani ([arXiv:2612.01666](https://arxiv.org/abs/2612.01666), *Resource Count Restores the Heisenberg Limit in Quantum Metrology*) study Resource Count Restores the Heisenberg Limit in Quantum Metrology.

## Our Verified Contribution

1. **Universal resource-accounting monotonicity proving accounting for positive ancillary/control resources (`nProbe + nAnc = nTot`) yields `nProbe * nProbe <= nTot * nTot`, preventing apparent super-Heisenberg inflation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Metrology Complete Resource-Count Heisenberg-Limit Restoration Bound) (Python `0/0/0`, `5a7af33e6d4b36fe`):** exact-Q/integer verification.
