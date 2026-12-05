# MedLean: A Modest Step Toward Reviving Formal Medical Verification as a Safety World Model in the Era of MLLMs: Constructive Lean 4 Universal Therapeutic-Window Safety Certificate proving any verified multi-dose regimen `k * d` whose per-dose prescription satisfies `dMin <= d <= dMax` obeys cumulative window `k * dMin <= k * d <= k * dMax` and preserves exact efficacy-plus-toxicity margin

- **Original Paper:** Zhihao Tang, Chao Li, Jun Zhao, [arXiv:2612.06157](https://arxiv.org/abs/2612.06157)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ac8722291b7f25b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_medlean_safety.py`](src/verify_medlean_safety.py), [`lean/MedleanSafety.lean`](lean/MedleanSafety.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhihao Tang, Chao Li, Jun Zhao ([arXiv:2612.06157](https://arxiv.org/abs/2612.06157), *MedLean: A Modest Step Toward Reviving Formal Medical Verification as a Safety World Model in the Era of MLLMs*) study MedLean: A Modest Step Toward Reviving Formal Medical Verification as a Safety World Model in the Era of MLLMs.

## Our Verified Contribution

1. **Universal Therapeutic-Window Safety Certificate proving any verified multi-dose regimen `k * d` whose per-dose prescription satisfies `dMin <= d <= dMax` obeys cumulative window `k * dMin <= k * d <= k * dMax` and preserves exact efficacy-plus-toxicity margin (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MedLean Formal Medical-Verification Therapeutic Dosage-Window Certificate) (Python `0/0/0`, `6ac8722291b7f25b`):** exact-Q/integer verification.
