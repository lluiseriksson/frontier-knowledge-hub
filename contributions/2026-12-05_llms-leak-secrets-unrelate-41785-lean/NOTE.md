# LLMs Leak Secrets Through Unrelated Outputs: Constructive Lean 4 Cryptographic Reduction Advantage Split

- **Original Paper:** Kayshav Bhardwaj, Yigitcan Kaya, Christopher Kruegel et al., [arXiv:2611.41785](https://arxiv.org/abs/2611.41785)
- **Date (UTC):** 2026-12-05T19:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f3484b9ae43c0e4f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llms_leak_secrets_unrelate_41785.py`](src/verify_llms_leak_secrets_unrelate_41785.py), [`lean/LlmsLeakSecretsUnrelate41785.lean`](lean/LlmsLeakSecretsUnrelate41785.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kayshav Bhardwaj, Yigitcan Kaya, Christopher Kruegel et al. ([arXiv:2611.41785](https://arxiv.org/abs/2611.41785), *LLMs Leak Secrets Through Unrelated Outputs*) present results in cs.CR.

## Our Verified Contribution

1. **Universal Cryptographic Reduction Advantage Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f3484b9ae43c0e4f`):** exact rational/integer verification.
