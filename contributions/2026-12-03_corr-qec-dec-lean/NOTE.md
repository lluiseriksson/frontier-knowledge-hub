# Fast and Accurate Correlated Decoding of Quantum Error-Correcting Codes: Constructive Lean 4 Universal QEC-round error monotonicity proving lowering per-round logical error (`eCorr <= eInd`) via correlated decoding bounds cumulative error across any `R` syndrome-extraction cycles (`R * eCorr <= R * eInd`)

- **Original Paper:** Yiming Zhang, Riling Li, Ke Liu, [arXiv:2612.01694](https://arxiv.org/abs/2612.01694)
- **Date (UTC):** 2026-12-04T07:17:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6f711771dd69053d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_corr_qec_dec.py`](src/verify_corr_qec_dec.py), [`lean/CorrQecDec.lean`](lean/CorrQecDec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yiming Zhang, Riling Li, Ke Liu ([arXiv:2612.01694](https://arxiv.org/abs/2612.01694), *Fast and Accurate Correlated Decoding of Quantum Error-Correcting Codes*) study Fast and Accurate Correlated Decoding of Quantum Error-Correcting Codes.

## Our Verified Contribution

1. **Universal QEC-round error monotonicity proving lowering per-round logical error (`eCorr <= eInd`) via correlated decoding bounds cumulative error across any `R` syndrome-extraction cycles (`R * eCorr <= R * eInd`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Correlated Quantum-Error-Correction Decoding Multi-Round Error-Suppression Bound) (Python `0/0/0`, `6f711771dd69053d`):** exact-Q/integer verification.
