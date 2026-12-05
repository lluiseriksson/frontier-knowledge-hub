# Exploiting non-Markovian information backflow in quantum error mitigation: Constructive Lean 4 Universal QEM Sampling Overhead Split proving memoryless Markovian ZNE/PEC mitigation burden `cMark` decomposed into recovered non-Markovian memory contribution `1 <= cBack` and reduced effective residual error `1 <= cRem` (`cBack + cRem = cMark`) satisfies `2 <= cMark`, `cBack < cMark`, and `cMark - cBack = cRem`.

- **Original Paper:** Xiantao Li, [arXiv:2611.41678](https://arxiv.org/abs/2611.41678)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ddccc05bb1aec28f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonmark_qem_back.py`](src/verify_nonmark_qem_back.py), [`lean/NonmarkQemBack.lean`](lean/NonmarkQemBack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiantao Li ([arXiv:2611.41678](https://arxiv.org/abs/2611.41678), *Exploiting non-Markovian information backflow in quantum error mitigation*) study Exploiting non-Markovian information backflow in quantum error mitigation.

## Our Verified Contribution

1. **Universal QEM Sampling Overhead Split proving memoryless Markovian ZNE/PEC mitigation burden `cMark` decomposed into recovered non-Markovian memory contribution `1 <= cBack` and reduced effective residual error `1 <= cRem` (`cBack + cRem = cMark`) satisfies `2 <= cMark`, `cBack < cMark`, and `cMark - cBack = cRem`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Markovian Information Backflow Quantum Error Mitigation Variance Partition) (Python `0/0/0`, `ddccc05bb1aec28f`):** exact-Q/integer verification.
