# Random forest-guided trust-region Bayesian optimisation for constrained structural design in mixed-variable, conditional design spaces: Constructive Lean 4 Universal Two-Step Trust-Region Radius Contraction proving consecutive halvings `2 * r1 <= r0` and `2 * r2 <= r1` enforce `4 * r2 <= r0`

- **Original Paper:** Tom van der Wee, Raluca-Ioana Ciobotia, Saullo G. P. Castro, [arXiv:2612.00459](https://arxiv.org/abs/2612.00459)
- **Date (UTC):** 2026-12-04T12:06:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4baa2e6029bebcea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rf_trbo_struct_des.py`](src/verify_rf_trbo_struct_des.py), [`lean/RfTrboStructDes.lean`](lean/RfTrboStructDes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tom van der Wee, Raluca-Ioana Ciobotia, Saullo G. P. Castro ([arXiv:2612.00459](https://arxiv.org/abs/2612.00459), *Random forest-guided trust-region Bayesian optimisation for constrained structural design in mixed-variable, conditional design spaces*) study Random forest-guided trust-region Bayesian optimisation for constrained structural design in mixed-variable, conditional design spaces.

## Our Verified Contribution

1. **Universal Two-Step Trust-Region Radius Contraction proving consecutive halvings `2 * r1 <= r0` and `2 * r2 <= r1` enforce `4 * r2 <= r0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Random-Forest Trust-Region Bayesian Optimization Contraction Bound) (Python `0/0/0`, `4baa2e6029bebcea`):** exact-Q/integer verification.
