# Validating Concurrent Correctness Witnesses with Ghosts by Thread-Modular Abstract Interpretation (Extended Version): Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Michael Schwarz, Zhendong Ang, Umang Mathur, [arXiv:2611.23792](https://arxiv.org/abs/2611.23792)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ad582f1f574112f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_validating_concurrent_corr_23792.py`](src/verify_validating_concurrent_corr_23792.py), [`lean/ValidatingConcurrentCorr23792.lean`](lean/ValidatingConcurrentCorr23792.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael Schwarz, Zhendong Ang, Umang Mathur ([arXiv:2611.23792](https://arxiv.org/abs/2611.23792), *Validating Concurrent Correctness Witnesses with Ghosts by Thread-Modular Abstract Interpretation (Extended Version)*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `6ad582f1f574112f`):** exact rational/integer verification.
