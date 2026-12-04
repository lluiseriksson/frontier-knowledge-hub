# JML: A Large-Scale Fongbe Speech Corpus for ASR and Tonal Modeling: Constructive Lean 4 Universal dataset-split accounting proving disjoint train, validation, and test partitions summing to `nTot` bound every split (`nTr <= nTot ∧ nDev <= nTot ∧ nTe <= nTot`)

- **Original Paper:** Fréjus A. A. Laleye, Gaëlle P. Gangbe, Imane A. Adeoti, Izzoudine M. L. Yahaya, Fabroni B. Yoclounon, Jean-Eudes D. Awanvoeke, [arXiv:2612.00019](https://arxiv.org/abs/2612.00019)
- **Date (UTC):** 2026-12-04T07:17:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f8feda205e33962`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jml_fongbe_asr.py`](src/verify_jml_fongbe_asr.py), [`lean/JmlFongbeAsr.lean`](lean/JmlFongbeAsr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fréjus A. A. Laleye, Gaëlle P. Gangbe, Imane A. Adeoti, Izzoudine M. L. Yahaya, Fabroni B. Yoclounon, Jean-Eudes D. Awanvoeke ([arXiv:2612.00019](https://arxiv.org/abs/2612.00019), *JML: A Large-Scale Fongbe Speech Corpus for ASR and Tonal Modeling*) study JML: A Large-Scale Fongbe Speech Corpus for ASR and Tonal Modeling.

## Our Verified Contribution

1. **Universal dataset-split accounting proving disjoint train, validation, and test partitions summing to `nTot` bound every split (`nTr <= nTot ∧ nDev <= nTot ∧ nTe <= nTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JML Fongbe ASR Speech-Corpus Disjoint-Split Conservation Law) (Python `0/0/0`, `7f8feda205e33962`):** exact-Q/integer verification.
