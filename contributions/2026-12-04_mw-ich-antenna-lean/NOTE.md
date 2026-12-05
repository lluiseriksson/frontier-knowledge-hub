# A Comparative Study of Antennas for Microwave Intracranial Haemorrhage Detection Based on Power Flow and Sensitivity Metrics: Constructive Lean 4 Universal Cranial Microwave Power Balance proving transmitted power `pTx = pBrain + pRefl` with skin-skull reflection `1 <= pRefl` strictly bounds coupled intracranial power `pBrain < pTx` with `pTx - pBrain = pRefl`.

- **Original Paper:** August Ekman, Mikael Persson, Andreas Fhager, [arXiv:2611.41135](https://arxiv.org/abs/2611.41135)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a01ca6d9701f3544`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mw_ich_antenna.py`](src/verify_mw_ich_antenna.py), [`lean/MwIchAntenna.lean`](lean/MwIchAntenna.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

August Ekman, Mikael Persson, Andreas Fhager ([arXiv:2611.41135](https://arxiv.org/abs/2611.41135), *A Comparative Study of Antennas for Microwave Intracranial Haemorrhage Detection Based on Power Flow and Sensitivity Metrics*) study A Comparative Study of Antennas for Microwave Intracranial Haemorrhage Detection Based on Power Flow and Sensitivity Metrics.

## Our Verified Contribution

1. **Universal Cranial Microwave Power Balance proving transmitted power `pTx = pBrain + pRefl` with skin-skull reflection `1 <= pRefl` strictly bounds coupled intracranial power `pBrain < pTx` with `pTx - pBrain = pRefl`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Microwave Intracranial-Haemorrhage Antenna Power-Flow Conservation) (Python `0/0/0`, `a01ca6d9701f3544`):** exact-Q/integer verification.
