# Rethinking Text Simplification Evaluation as Preference Learning: Constructive Lean 4 Universal Bradley-Terry Preference Transitivity proving ordered simplification preference scores `sA < sB < sC` enforce strict transitivity `sA < sC` with exact margin composition `(sB - sA) + (sC - sB) = sC - sA`

- **Original Paper:** Michele Papucci, Felice Dell'Orletta, Giulia Venturi, [arXiv:2612.06254](https://arxiv.org/abs/2612.06254)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1de81c1c16ec1343`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_txt_simp_pref.py`](src/verify_txt_simp_pref.py), [`lean/TxtSimpPref.lean`](lean/TxtSimpPref.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michele Papucci, Felice Dell'Orletta, Giulia Venturi ([arXiv:2612.06254](https://arxiv.org/abs/2612.06254), *Rethinking Text Simplification Evaluation as Preference Learning*) study Rethinking Text Simplification Evaluation as Preference Learning.

## Our Verified Contribution

1. **Universal Bradley-Terry Preference Transitivity proving ordered simplification preference scores `sA < sB < sC` enforce strict transitivity `sA < sC` with exact margin composition `(sB - sA) + (sC - sB) = sC - sA` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Text-Simplification Preference-Learning Strict Transitivity & Margin Additivity) (Python `0/0/0`, `1de81c1c16ec1343`):** exact-Q/integer verification.
