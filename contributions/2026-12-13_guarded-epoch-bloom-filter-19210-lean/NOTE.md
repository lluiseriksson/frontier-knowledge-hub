# Guarded Epoch Bloom Filters for Sliding-Window Membership: Constructive Lean 4 Algorithmic Complexity-Precision Tradeoff

- **Original Paper:** Faruk Alpay, Levent Sarioglu, [arXiv:2606.19210](https://arxiv.org/abs/2606.19210)
- **Date (UTC):** 2026-12-13T14:07:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`79376aeef04e4917`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_guarded_epoch_bloom_filter_19210.py`](src/verify_guarded_epoch_bloom_filter_19210.py), [`lean/GuardedEpochBloomFilter19210.lean`](lean/GuardedEpochBloomFilter19210.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Faruk Alpay, Levent Sarioglu ([arXiv:2606.19210](https://arxiv.org/abs/2606.19210), *Guarded Epoch Bloom Filters for Sliding-Window Membership*) present results in cs.DS.

## Our Verified Contribution

1. **Universal Algorithmic Complexity-Precision Tradeoff (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `79376aeef04e4917`):** exact rational/integer verification.
