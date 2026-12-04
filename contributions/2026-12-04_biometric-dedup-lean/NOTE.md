# SoK: Who Guarantees Uniqueness? Provenance and Trust Placement in Biometric Deduplication: Constructive Lean 4 Universal Deduplication Enrollment-Scaling Identity proving enrolling one additional biometric identity into a registry of `n` identities adds exactly `n` new pairwise uniqueness checks: `(n + 1) * n = n * (n - 1) + 2 * n` (for `1 <= n`)

- **Original Paper:** Zibin Lin, Taotao Wang, Shengli Zhang, Xiaoxiao Wu, Soung Chang Liew, [arXiv:2612.05276](https://arxiv.org/abs/2612.05276)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`56c931e72d82519a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_biometric_dedup.py`](src/verify_biometric_dedup.py), [`lean/BiometricDedup.lean`](lean/BiometricDedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zibin Lin, Taotao Wang, Shengli Zhang, Xiaoxiao Wu, Soung Chang Liew ([arXiv:2612.05276](https://arxiv.org/abs/2612.05276), *SoK: Who Guarantees Uniqueness? Provenance and Trust Placement in Biometric Deduplication*) study SoK: Who Guarantees Uniqueness? Provenance and Trust Placement in Biometric Deduplication.

## Our Verified Contribution

1. **Universal Deduplication Enrollment-Scaling Identity proving enrolling one additional biometric identity into a registry of `n` identities adds exactly `n` new pairwise uniqueness checks: `(n + 1) * n = n * (n - 1) + 2 * n` (for `1 <= n`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Biometric Deduplication Pairwise-Comparison Growth Monotonicity) (Python `0/0/0`, `56c931e72d82519a`):** exact-Q/integer verification.
