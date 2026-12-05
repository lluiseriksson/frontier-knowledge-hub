# EduCS: A Mandarin-English Code-Switched Educational Corpus with IPA Annotations for Speech Generation: Constructive Lean 4 Universal Bilingual Code-Switch Partition proving positive Mandarin tokens `1 <= nZh` and embedded English tokens `1 <= nEn` strictly expand utterance IPA length `nZh < nZh + nEn ∧ nEn < nZh + nEn` with exact English recovery `(nZh + nEn) - nZh = nEn`.

- **Original Paper:** Chang Liu, Yuan-Jie Dong, Rui Song, Ya-Jun Hu, Lei Sun, Jian-Qing Gao, [arXiv:2612.05123](https://arxiv.org/abs/2612.05123)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`75c047a4b907c693`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_educs_ipa_corp.py`](src/verify_educs_ipa_corp.py), [`lean/EducsIpaCorp.lean`](lean/EducsIpaCorp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chang Liu, Yuan-Jie Dong, Rui Song, Ya-Jun Hu, Lei Sun, Jian-Qing Gao ([arXiv:2612.05123](https://arxiv.org/abs/2612.05123), *EduCS: A Mandarin-English Code-Switched Educational Corpus with IPA Annotations for Speech Generation*) study EduCS: A Mandarin-English Code-Switched Educational Corpus with IPA Annotations for Speech Generation.

## Our Verified Contribution

1. **Universal Bilingual Code-Switch Partition proving positive Mandarin tokens `1 <= nZh` and embedded English tokens `1 <= nEn` strictly expand utterance IPA length `nZh < nZh + nEn ∧ nEn < nZh + nEn` with exact English recovery `(nZh + nEn) - nZh = nEn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EduCS Mandarin-English Code-Switched IPA Token Composition Identity) (Python `0/0/0`, `75c047a4b907c693`):** exact-Q/integer verification.
