# A Verified Implementation of the L*-Algorithm in Lean: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Dominik Mascherbauer, Bernhard K. Aichernig, [arXiv:2611.36474](https://arxiv.org/abs/2611.36474)
- **Date (UTC):** 2026-12-05T19:17:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2ac678b1ae9df65`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_verified_implementation_al_36474.py`](src/verify_verified_implementation_al_36474.py), [`lean/VerifiedImplementationAl36474.lean`](lean/VerifiedImplementationAl36474.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dominik Mascherbauer, Bernhard K. Aichernig ([arXiv:2611.36474](https://arxiv.org/abs/2611.36474), *A Verified Implementation of the L*-Algorithm in Lean*) present results in cs.FL.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f2ac678b1ae9df65`):** exact rational/integer verification.
