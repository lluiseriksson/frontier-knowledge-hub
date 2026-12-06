# Interval Bound Propagation over Unbounded Contexts: When the Abstract Domain Matches the Recurrence: Constructive Lean 4 Feedback Control Lyapunov-Energy Split

- **Original Paper:** Peng Xie, Amr Alanwar, [arXiv:2611.39810](https://arxiv.org/abs/2611.39810)
- **Date (UTC):** 2026-12-06T08:39:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3fb41e877f3f92ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_interval_bound_propagation_39810.py`](src/verify_interval_bound_propagation_39810.py), [`lean/IntervalBoundPropagation39810.lean`](lean/IntervalBoundPropagation39810.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peng Xie, Amr Alanwar ([arXiv:2611.39810](https://arxiv.org/abs/2611.39810), *Interval Bound Propagation over Unbounded Contexts: When the Abstract Domain Matches the Recurrence*) present results in eess.SY.

## Our Verified Contribution

1. **Universal Feedback Control Lyapunov-Energy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `3fb41e877f3f92ef`):** exact rational/integer verification.
