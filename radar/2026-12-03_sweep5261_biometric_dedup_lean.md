# Sweep #5261 — SoK: Who Guarantees Uniqueness? Provenance and Trust Placement in Biometric Deduplication: Constructive Lean 4 Universal Deduplication Enrollment-Scaling Identity proving enrolling one additional biometric identity into a registry of `n` identities adds exactly `n` new pairwise uniqueness checks: `(n + 1) * n = n * (n - 1) + 2 * n` (for `1 <= n`) (`arXiv:2612.05276`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zibin Lin, Taotao Wang, Shengli Zhang, Xiaoxiao Wu, Soung Chang Liew ([arXiv:2612.05276](https://arxiv.org/abs/2612.05276))
- **Contribution:** `contributions/2026-12-04_biometric-dedup-lean` (#5097)
- **Verification:** Python `0/0/0` (`56c931e72d82519a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Deduplication Enrollment-Scaling Identity proving enrolling one additional biometric identity into a registry of `n` identities adds exactly `n` new pairwise uniqueness checks: `(n + 1) * n = n * (n - 1) + 2 * n` (for `1 <= n`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Biometric Deduplication Pairwise-Comparison Growth Monotonicity) (`0/0/0`):** exact arithmetic audit (`56c931e72d82519a`).
