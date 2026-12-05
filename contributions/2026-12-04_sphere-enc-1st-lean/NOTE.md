# Sphere Encoders for One-Step Text-to-Image Generation: Constructive Lean 4 Universal Antipodal Hypersphere-Norm Invariance proving reflecting any 3D integer latent `(x, y, z)` to `(-x, -y, -z)` preserves exact squared radius `(-x)*(-x) + (-y)*(-y) + (-z)*(-z) = x*x + y*y + z*z` and obeys non-negativity

- **Original Paper:** Ruchit Rawal, Menglin Jia, Kaiyu Yue, Tom Goldstein, [arXiv:2612.06311](https://arxiv.org/abs/2612.06311)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8cc84557e1a104fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sphere_enc_1st.py`](src/verify_sphere_enc_1st.py), [`lean/SphereEnc1st.lean`](lean/SphereEnc1st.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruchit Rawal, Menglin Jia, Kaiyu Yue, Tom Goldstein ([arXiv:2612.06311](https://arxiv.org/abs/2612.06311), *Sphere Encoders for One-Step Text-to-Image Generation*) study Sphere Encoders for One-Step Text-to-Image Generation.

## Our Verified Contribution

1. **Universal Antipodal Hypersphere-Norm Invariance proving reflecting any 3D integer latent `(x, y, z)` to `(-x, -y, -z)` preserves exact squared radius `(-x)*(-x) + (-y)*(-y) + (-z)*(-z) = x*x + y*y + z*z` and obeys non-negativity (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sphere Encoders Hyperspherical Antipodal Norm-Preservation Identity) (Python `0/0/0`, `8cc84557e1a104fd`):** exact-Q/integer verification.
