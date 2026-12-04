# CityPedia: Mask-Grounded Concept Acquisition for Urban Visual Analysis: Constructive Lean 4 Universal amortized-indexing dominance proving one-time encoding plus `q` lightweight mask queries (`fEnc + q * mMatch`) strictly beats `q` full archive rescans (`q * fEnc`) whenever `q * mMatch < (q - 1) * fEnc`

- **Original Paper:** Ruixuan Zhang, Juexiao Zhang, Zerun Liu, Kaan Ozbay, Chen Feng, [arXiv:2612.00548](https://arxiv.org/abs/2612.00548)
- **Date (UTC):** 2026-12-04T02:34:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`69be1d5f072b0baf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_citypedia_amortize.py`](src/verify_citypedia_amortize.py), [`lean/CitypediaAmortize.lean`](lean/CitypediaAmortize.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruixuan Zhang, Juexiao Zhang, Zerun Liu, Kaan Ozbay, Chen Feng ([arXiv:2612.00548](https://arxiv.org/abs/2612.00548), *CityPedia: Mask-Grounded Concept Acquisition for Urban Visual Analysis*) study CityPedia: Mask-Grounded Concept Acquisition for Urban Visual Analysis.

## Our Verified Contribution

1. **Universal amortized-indexing dominance proving one-time encoding plus `q` lightweight mask queries (`fEnc + q * mMatch`) strictly beats `q` full archive rescans (`q * fEnc`) whenever `q * mMatch < (q - 1) * fEnc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CityPedia Amortized Mask-Grounded Urban Video Archive Speedup) (Python `0/0/0`, `69be1d5f072b0baf`):** exact-Q/integer verification.
