# CORO-V: Consistent Orientations of Multiple Objects in Video: Constructive Lean 4 Universal 3-frame orientation total-variation inequality (`|t3 - t1| <= |t2 - t1| + |t3 - t2|`) with exact equality on monotone rotations `t1 <= t2 <= t3`

- **Original Paper:** Taha Koleilat, Alborz Rezazadeh Sereshkeh, Srinivas Parthasarathy, Sowndarya Sundar, Bryan A. Plummer, Kah Kuen Fu, [arXiv:2612.04204](https://arxiv.org/abs/2612.04204)
- **Date (UTC):** 2026-12-04T02:34:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6f0606995c98ad5a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_corov_orient_smooth.py`](src/verify_corov_orient_smooth.py), [`lean/CorovOrientSmooth.lean`](lean/CorovOrientSmooth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taha Koleilat, Alborz Rezazadeh Sereshkeh, Srinivas Parthasarathy, Sowndarya Sundar, Bryan A. Plummer, Kah Kuen Fu ([arXiv:2612.04204](https://arxiv.org/abs/2612.04204), *CORO-V: Consistent Orientations of Multiple Objects in Video*) study CORO-V: Consistent Orientations of Multiple Objects in Video.

## Our Verified Contribution

1. **Universal 3-frame orientation total-variation inequality (`|t3 - t1| <= |t2 - t1| + |t3 - t2|`) with exact equality on monotone rotations `t1 <= t2 <= t3` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CORO-V Temporal Orientation Total-Variation Lower Bound) (Python `0/0/0`, `6f0606995c98ad5a`):** exact-Q/integer verification.
