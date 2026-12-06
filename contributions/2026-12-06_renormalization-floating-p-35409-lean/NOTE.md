# A note on the renormalization of floating-point expansions: Constructive Lean 4 Numerical-Analysis Convergence-Error Split

- **Original Paper:** Yuanyuan Yang, [arXiv:2611.35409](https://arxiv.org/abs/2611.35409)
- **Date (UTC):** 2026-12-06T18:24:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e9240027436c286`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_renormalization_floating_p_35409.py`](src/verify_renormalization_floating_p_35409.py), [`lean/RenormalizationFloatingP35409.lean`](lean/RenormalizationFloatingP35409.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuanyuan Yang ([arXiv:2611.35409](https://arxiv.org/abs/2611.35409), *A note on the renormalization of floating-point expansions*) present results in math.NA.

## Our Verified Contribution

1. **Universal Numerical-Analysis Convergence-Error Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `7e9240027436c286`):** exact rational/integer verification.
