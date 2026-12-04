# MARPA: A Multi-Agent Large Language Model Framework Grounding Personalised Physical Activity Recommendations in Temporal Wearable Data: Constructive Lean 4 Universal Daily-Wearable Activity Conservation proving moderate-vigorous `mMvpa`, light `mLight`, and sedentary/sleep `mSed` minutes summing to `mDay` (`mMvpa + mLight + mSed = mDay`) satisfy `mMvpa + mLight <= mDay ∧ mDay - (mMvpa + mLight) = mSed`

- **Original Paper:** Xiaotong Yu, Joshua Y. Kim, HaeJin Lee, Xumou Zhang, Corinne Caillaud, Kalina Yacef, [arXiv:2612.04820](https://arxiv.org/abs/2612.04820)
- **Date (UTC):** 2026-12-04T18:59:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81b09d4123606cbf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_marpa_wearable.py`](src/verify_marpa_wearable.py), [`lean/MarpaWearable.lean`](lean/MarpaWearable.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaotong Yu, Joshua Y. Kim, HaeJin Lee, Xumou Zhang, Corinne Caillaud, Kalina Yacef ([arXiv:2612.04820](https://arxiv.org/abs/2612.04820), *MARPA: A Multi-Agent Large Language Model Framework Grounding Personalised Physical Activity Recommendations in Temporal Wearable Data*) study MARPA: A Multi-Agent Large Language Model Framework Grounding Personalised Physical Activity Recommendations in Temporal Wearable Data.

## Our Verified Contribution

1. **Universal Daily-Wearable Activity Conservation proving moderate-vigorous `mMvpa`, light `mLight`, and sedentary/sleep `mSed` minutes summing to `mDay` (`mMvpa + mLight + mSed = mDay`) satisfy `mMvpa + mLight <= mDay ∧ mDay - (mMvpa + mLight) = mSed` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MARPA Temporal Wearable Daily-Activity Budget Conservation) (Python `0/0/0`, `81b09d4123606cbf`):** exact-Q/integer verification.
