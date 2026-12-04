# Vocabulary Adaptation for Modeling Cross-Lingual Transfer in Second Language Models: Constructive Lean 4 Universal Fertility-Reduction Token Savings proving adapted subword fertility `fAdp < fBase` across `w >= 1` words strictly shrinks encoded token count `w * fAdp < w * fBase` by exact `w * (fBase - fAdp)`

- **Original Paper:** Zhuojing Huang, Miyu Oba, Lisa Beinborn, [arXiv:2612.05816](https://arxiv.org/abs/2612.05816)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6fd2011f65d1178`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vocab_adapt_l2.py`](src/verify_vocab_adapt_l2.py), [`lean/VocabAdaptL2.lean`](lean/VocabAdaptL2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuojing Huang, Miyu Oba, Lisa Beinborn ([arXiv:2612.05816](https://arxiv.org/abs/2612.05816), *Vocabulary Adaptation for Modeling Cross-Lingual Transfer in Second Language Models*) study Vocabulary Adaptation for Modeling Cross-Lingual Transfer in Second Language Models.

## Our Verified Contribution

1. **Universal Fertility-Reduction Token Savings proving adapted subword fertility `fAdp < fBase` across `w >= 1` words strictly shrinks encoded token count `w * fAdp < w * fBase` by exact `w * (fBase - fAdp)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Lingual L2 Vocabulary-Adaptation Fertility Compression Bound) (Python `0/0/0`, `d6fd2011f65d1178`):** exact-Q/integer verification.
