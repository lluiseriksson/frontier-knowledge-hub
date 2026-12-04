# ODySE: Evidence-Selected Minority-Aware Ranking for Pluralistic Preferences: Constructive Lean 4 Universal pluralistic slate-floor guarantee proving reserving `1 <= qMin <= K` minority-evidence slots strictly bounds majority slots below total slate length (`K - qMin < K` and `(K - qMin) + qMin = K`)

- **Original Paper:** Yujin Park, Ikbeom Jang, [arXiv:2612.01442](https://arxiv.org/abs/2612.01442)
- **Date (UTC):** 2026-12-04T09:45:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a345c2f50101f99e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_odyse_minority_rank.py`](src/verify_odyse_minority_rank.py), [`lean/OdyseMinorityRank.lean`](lean/OdyseMinorityRank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yujin Park, Ikbeom Jang ([arXiv:2612.01442](https://arxiv.org/abs/2612.01442), *ODySE: Evidence-Selected Minority-Aware Ranking for Pluralistic Preferences*) study ODySE: Evidence-Selected Minority-Aware Ranking for Pluralistic Preferences.

## Our Verified Contribution

1. **Universal pluralistic slate-floor guarantee proving reserving `1 <= qMin <= K` minority-evidence slots strictly bounds majority slots below total slate length (`K - qMin < K` and `(K - qMin) + qMin = K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ODySE Minority-Aware Pluralistic Ranking Floor Conservation) (Python `0/0/0`, `a345c2f50101f99e`):** exact-Q/integer verification.
