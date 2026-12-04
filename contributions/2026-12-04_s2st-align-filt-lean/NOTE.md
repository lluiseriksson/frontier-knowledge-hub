# Grounding and Source Dependence: Complementary Alignment Scoring for S2ST Data Filtering: Constructive Lean 4 Universal data-filtering partition proving retained aligned pairs plus filtered noisy pairs (`nKeep + nFilt = nRaw`) bounds retained corpus size (`nKeep <= nRaw`) and uniquely fixes discarded pairs (`nFilt = nRaw - nKeep`)

- **Original Paper:** Qixu Chen, Satoshi Nakamura, [arXiv:2612.02017](https://arxiv.org/abs/2612.02017)
- **Date (UTC):** 2026-12-04T09:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7310bd994a3e1c0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_s2st_align_filt.py`](src/verify_s2st_align_filt.py), [`lean/S2stAlignFilt.lean`](lean/S2stAlignFilt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qixu Chen, Satoshi Nakamura ([arXiv:2612.02017](https://arxiv.org/abs/2612.02017), *Grounding and Source Dependence: Complementary Alignment Scoring for S2ST Data Filtering*) study Grounding and Source Dependence: Complementary Alignment Scoring for S2ST Data Filtering.

## Our Verified Contribution

1. **Universal data-filtering partition proving retained aligned pairs plus filtered noisy pairs (`nKeep + nFilt = nRaw`) bounds retained corpus size (`nKeep <= nRaw`) and uniquely fixes discarded pairs (`nFilt = nRaw - nKeep`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (S2ST Complementary-Alignment Corpus-Filtering Partition Conservation) (Python `0/0/0`, `d7310bd994a3e1c0`):** exact-Q/integer verification.
