# Real-Time Pareto Strategy Synthesis for Single-Pursuer Multi-Evader Target Guarding Under Asymmetric Information: Constructive Lean 4 Universal 2-Objective Pareto-Dominance Transitivity proving weak Pareto dominance `(c1 <= b1 ∧ c2 <= b2)` composed with `(b1 <= a1 ∧ b2 <= a2)` preserves componentwise dominance `c1 <= a1 ∧ c2 <= a2` and scalarized sum dominance `c1 + c2 <= a1 + a2`

- **Original Paper:** Abinash Agasti, Jitesh Mohanan, Nikhil Sobanbabu, Puduru Viswanadha Reddy, Bharath Bhikkaji, [arXiv:2612.05312](https://arxiv.org/abs/2612.05312)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f304c875ef5a6d56`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pareto_guard_pe.py`](src/verify_pareto_guard_pe.py), [`lean/ParetoGuardPe.lean`](lean/ParetoGuardPe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abinash Agasti, Jitesh Mohanan, Nikhil Sobanbabu, Puduru Viswanadha Reddy, Bharath Bhikkaji ([arXiv:2612.05312](https://arxiv.org/abs/2612.05312), *Real-Time Pareto Strategy Synthesis for Single-Pursuer Multi-Evader Target Guarding Under Asymmetric Information*) study Real-Time Pareto Strategy Synthesis for Single-Pursuer Multi-Evader Target Guarding Under Asymmetric Information.

## Our Verified Contribution

1. **Universal 2-Objective Pareto-Dominance Transitivity proving weak Pareto dominance `(c1 <= b1 ∧ c2 <= b2)` composed with `(b1 <= a1 ∧ b2 <= a2)` preserves componentwise dominance `c1 <= a1 ∧ c2 <= a2` and scalarized sum dominance `c1 + c2 <= a1 + a2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Single-Pursuer Multi-Evader Target-Guarding Pareto-Dominance Transitivity) (Python `0/0/0`, `f304c875ef5a6d56`):** exact-Q/integer verification.
