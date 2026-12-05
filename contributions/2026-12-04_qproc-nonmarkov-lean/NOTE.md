# Learning non-Markovian noise on a quantum processor: Constructive Lean 4 Universal Split Conservation proving memoryless Markovian error weight `eMk` and non-Markovian bath correlation weight `1 <= eNm` (`eMk + eNm = eTot`) satisfies `eMk < nTot` and `nTot - eMk = eNm`

- **Original Paper:** Jasleen Kaur, Abhinash Kumar Roy, Alexei Gilchrist et al., [arXiv:2611.40724](https://arxiv.org/abs/2611.40724)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4fa431585c7633b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qproc_nonmarkov.py`](src/verify_qproc_nonmarkov.py), [`lean/QprocNonmarkov.lean`](lean/QprocNonmarkov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jasleen Kaur, Abhinash Kumar Roy, Alexei Gilchrist et al. ([arXiv:2611.40724](https://arxiv.org/abs/2611.40724), *Learning non-Markovian noise on a quantum processor*) study Learning non-Markovian noise on a quantum processor.

## Our Verified Contribution

1. **Universal Split Conservation proving memoryless Markovian error weight `eMk` and non-Markovian bath correlation weight `1 <= eNm` (`eMk + eNm = eTot`) satisfies `eMk < nTot` and `nTot - eMk = eNm` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum-Processor Non-Markovian Memory vs Markovian Noise Partition) (Python `0/0/0`, `d4fa431585c7633b`):** exact-Q/integer verification.
