# Your 3D Tracker Can Do Better Without Retraining: Constructive Lean 4 Universal Test-Time 3D-Error Contraction proving that positive refinement reduction `gain >= 1` with `eRef + gain = eRaw` enforces strict 3D endpoint error improvement `eRef < eRaw ∧ eRaw - eRef = gain`

- **Original Paper:** Seokyeong Lee, Jahyeok Koo, Seokju Cho, Ines Hyeonsu Kim, Junghyun Park, Jaeyeong Kim, Mungyeom Kim, Seungryong Kim, [arXiv:2612.04828](https://arxiv.org/abs/2612.04828)
- **Date (UTC):** 2026-12-04T18:59:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f898be06764a0caf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tracker3d_noretr.py`](src/verify_tracker3d_noretr.py), [`lean/Tracker3dNoretr.lean`](lean/Tracker3dNoretr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seokyeong Lee, Jahyeok Koo, Seokju Cho, Ines Hyeonsu Kim, Junghyun Park, Jaeyeong Kim, Mungyeom Kim, Seungryong Kim ([arXiv:2612.04828](https://arxiv.org/abs/2612.04828), *Your 3D Tracker Can Do Better Without Retraining*) study Your 3D Tracker Can Do Better Without Retraining.

## Our Verified Contribution

1. **Universal Test-Time 3D-Error Contraction proving that positive refinement reduction `gain >= 1` with `eRef + gain = eRaw` enforces strict 3D endpoint error improvement `eRef < eRaw ∧ eRaw - eRef = gain` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Retraining-Free 3D-Tracker Test-Time Refinement Error Contraction) (Python `0/0/0`, `f898be06764a0caf`):** exact-Q/integer verification.
