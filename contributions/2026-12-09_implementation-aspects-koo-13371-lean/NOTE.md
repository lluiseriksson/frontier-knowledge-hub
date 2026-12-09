# Implementation aspects of Koopman models for control - A tutorial: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Alex Erdin, Janani Venkatasubramanian, Lea Bold et al., [arXiv:2612.13371](https://arxiv.org/abs/2612.13371)
- **Date (UTC):** 2026-12-09T20:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e8aa65bd3facd61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_implementation_aspects_koo_13371.py`](src/verify_implementation_aspects_koo_13371.py), [`lean/ImplementationAspectsKoo13371.lean`](lean/ImplementationAspectsKoo13371.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alex Erdin, Janani Venkatasubramanian, Lea Bold et al. ([arXiv:2612.13371](https://arxiv.org/abs/2612.13371), *Implementation aspects of Koopman models for control - A tutorial*) present results in eess.SY.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `5e8aa65bd3facd61`):** exact rational/integer verification.
