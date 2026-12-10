# A note on the reduction from LTLf to LTL: Constructive Lean 4 Algorithmic Complexity-Precision Tradeoff

- **Original Paper:** Alexandre Duret-Lutz, [arXiv:2609.00379](https://arxiv.org/abs/2609.00379)
- **Date (UTC):** 2026-12-10T08:34:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48cec31fd6006f36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reduction_ltlf_ltl_00379.py`](src/verify_reduction_ltlf_ltl_00379.py), [`lean/ReductionLtlfLtl00379.lean`](lean/ReductionLtlfLtl00379.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexandre Duret-Lutz ([arXiv:2609.00379](https://arxiv.org/abs/2609.00379), *A note on the reduction from LTLf to LTL*) present results in cs.FL.

## Our Verified Contribution

1. **Universal Algorithmic Complexity-Precision Tradeoff (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `48cec31fd6006f36`):** exact rational/integer verification.
