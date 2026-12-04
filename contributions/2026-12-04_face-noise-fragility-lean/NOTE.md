# Noise Stability Predicts Which Face Images Are Easy to Attack: A Benchmark of Fragility Estimators Across Face Recognizers: Constructive Lean 4 Universal fragility-radius ordering proving whenever an image's noise-stability margin `rFrag` is strictly below attack budget `eps` and a robust image exceeds it (`rFrag < eps` and `eps < rRob`), their resilience gap is strictly positive (`rFrag + 2 <= rRob` and `1 <= rRob - rFrag`)

- **Original Paper:** Alexander Apartsin, Yehudit Aperstein, [arXiv:2612.01708](https://arxiv.org/abs/2612.01708)
- **Date (UTC):** 2026-12-04T09:44:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86dc61349f67daf2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_face_noise_fragility.py`](src/verify_face_noise_fragility.py), [`lean/FaceNoiseFragility.lean`](lean/FaceNoiseFragility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Apartsin, Yehudit Aperstein ([arXiv:2612.01708](https://arxiv.org/abs/2612.01708), *Noise Stability Predicts Which Face Images Are Easy to Attack: A Benchmark of Fragility Estimators Across Face Recognizers*) study Noise Stability Predicts Which Face Images Are Easy to Attack: A Benchmark of Fragility Estimators Across Face Recognizers.

## Our Verified Contribution

1. **Universal fragility-radius ordering proving whenever an image's noise-stability margin `rFrag` is strictly below attack budget `eps` and a robust image exceeds it (`rFrag < eps` and `eps < rRob`), their resilience gap is strictly positive (`rFrag + 2 <= rRob` and `1 <= rRob - rFrag`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Face-Recognizer Noise-Stability Fragility Ordering) (Python `0/0/0`, `86dc61349f67daf2`):** exact-Q/integer verification.
