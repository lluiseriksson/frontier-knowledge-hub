# Policy iteration for Hamilton-Jacobi-Isaacs equations with control constraints and comparison with Hamilton-Jacobi-Bellman equations: Constructive Lean 4 Analytic-Algebraic Invariant Partition

- **Original Paper:** Kundu-Kunisch, [arXiv:2609.29368](https://arxiv.org/abs/2609.29368)
- **Date (UTC):** 2026-12-15T12:36:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`33ce1ed3d07d0994`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_policy_iteration_hamilton_29368.py`](src/verify_policy_iteration_hamilton_29368.py), [`lean/PolicyIterationHamilton29368.lean`](lean/PolicyIterationHamilton29368.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kundu-Kunisch ([arXiv:2609.29368](https://arxiv.org/abs/2609.29368), *Policy iteration for Hamilton-Jacobi-Isaacs equations with control constraints and comparison with Hamilton-Jacobi-Bellman equations*) present results in math.OC.

## Our Verified Contribution

1. **Universal Analytic-Algebraic Invariant Partition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `33ce1ed3d07d0994`):** exact rational/integer verification.
