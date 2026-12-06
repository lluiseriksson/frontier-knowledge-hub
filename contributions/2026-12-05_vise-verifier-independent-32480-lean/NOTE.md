# VISE: Verifier-Independent Skill Self-Evolution with Feedback from Tool Implementations: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Yuxuan Liu, Chongyang Du, Yuhao Zhang et al., [arXiv:2611.32480](https://arxiv.org/abs/2611.32480)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be3a8e6edfe24840`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vise_verifier_independent_32480.py`](src/verify_vise_verifier_independent_32480.py), [`lean/ViseVerifierIndependent32480.lean`](lean/ViseVerifierIndependent32480.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxuan Liu, Chongyang Du, Yuhao Zhang et al. ([arXiv:2611.32480](https://arxiv.org/abs/2611.32480), *VISE: Verifier-Independent Skill Self-Evolution with Feedback from Tool Implementations*) present results in cs.AI.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `be3a8e6edfe24840`):** exact rational/integer verification.
