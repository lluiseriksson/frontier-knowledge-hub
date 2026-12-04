# CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization: Constructive Lean 4 Universal Contrast-Aware Rollout Token Bound proving partitioning `r1 + r2 + r3 <= R` group rollouts across three difficulty strata of length `L` guarantees total rollout tokens `r1 * L + r2 * L + r3 * L <= R * L`

- **Original Paper:** Caleb Nguyen, Meilin Chen, Nadia Kowalski, Arjun Subramanian, [arXiv:2612.05757](https://arxiv.org/abs/2612.05757)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e320ec1f1555bab3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_carat_grpo.py`](src/verify_carat_grpo.py), [`lean/CaratGrpo.lean`](lean/CaratGrpo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Caleb Nguyen, Meilin Chen, Nadia Kowalski, Arjun Subramanian ([arXiv:2612.05757](https://arxiv.org/abs/2612.05757), *CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization*) study CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization.

## Our Verified Contribution

1. **Universal Contrast-Aware Rollout Token Bound proving partitioning `r1 + r2 + r3 <= R` group rollouts across three difficulty strata of length `L` guarantees total rollout tokens `r1 * L + r2 * L + r3 * L <= R * L` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CARAT Token-Normalized GRPO Rollout-Budget Allocation Bound) (Python `0/0/0`, `e320ec1f1555bab3`):** exact-Q/integer verification.
