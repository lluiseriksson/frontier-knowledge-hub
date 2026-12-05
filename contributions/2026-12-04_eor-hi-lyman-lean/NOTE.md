# Constraining the end of reionization with high-order Lyman-series absorption: Constructive Lean 4 Universal Lyman-Series Sightline Partition proving partitioning `tot` quasar-spectrum pixels into opaque neutral dark-gap pixels `dark` and transmitted pixels `1 <= tr` (`dark + tr = tot`) yields `dark < tot` and `tot - dark = tr`.

- **Original Paper:** Seyedazim Hashemi, George D. Becker, Yongda Zhu et al., [arXiv:2611.37928](https://arxiv.org/abs/2611.37928)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e2eb2594ca87e10`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eor_hi_lyman.py`](src/verify_eor_hi_lyman.py), [`lean/EorHiLyman.lean`](lean/EorHiLyman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seyedazim Hashemi, George D. Becker, Yongda Zhu et al. ([arXiv:2611.37928](https://arxiv.org/abs/2611.37928), *Constraining the end of reionization with high-order Lyman-series absorption*) study Constraining the end of reionization with high-order Lyman-series absorption.

## Our Verified Contribution

1. **Universal Lyman-Series Sightline Partition proving partitioning `tot` quasar-spectrum pixels into opaque neutral dark-gap pixels `dark` and transmitted pixels `1 <= tr` (`dark + tr = tot`) yields `dark < tot` and `tot - dark = tr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Order Lyman-Series Dark-Pixel vs Transmitted-Flux Sightline Conservation) (Python `0/0/0`, `4e2eb2594ca87e10`):** exact-Q/integer verification.
