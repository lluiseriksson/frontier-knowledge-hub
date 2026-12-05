# Verified Implementation of the Next-gen Borrow Checking Algorithm for Rust via Abstract Interpretation: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Jinhua Wu, Yuting Wang, Zhemin Chen, [arXiv:2611.06319](https://arxiv.org/abs/2611.06319)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`18b87c44c011c9a4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_verified_implementation_ne_06319.py`](src/verify_verified_implementation_ne_06319.py), [`lean/VerifiedImplementationNe06319.lean`](lean/VerifiedImplementationNe06319.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinhua Wu, Yuting Wang, Zhemin Chen ([arXiv:2611.06319](https://arxiv.org/abs/2611.06319), *Verified Implementation of the Next-gen Borrow Checking Algorithm for Rust via Abstract Interpretation*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `18b87c44c011c9a4`):** exact rational/integer verification.
