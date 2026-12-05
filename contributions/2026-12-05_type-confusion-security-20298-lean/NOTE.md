# Type-Confusion Security: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Silei Ren, Hanxi Chen, Suraaj Kanniwadi et al., [arXiv:2611.20298](https://arxiv.org/abs/2611.20298)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da25e0d9743efbc6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_type_confusion_security_20298.py`](src/verify_type_confusion_security_20298.py), [`lean/TypeConfusionSecurity20298.lean`](lean/TypeConfusionSecurity20298.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Silei Ren, Hanxi Chen, Suraaj Kanniwadi et al. ([arXiv:2611.20298](https://arxiv.org/abs/2611.20298), *Type-Confusion Security*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `da25e0d9743efbc6`):** exact rational/integer verification.
