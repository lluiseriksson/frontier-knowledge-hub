# Linked flows - accelerating flow matching using instantaneous transformations: Constructive Lean 4 Universal batch NFE reduction proving one-step instantaneous linked-flow sampling across `B` samples saves exact `B * (N - 1)` network evaluations compared to `N`-step (`N >= 1`) flow-matching ODE integration

- **Original Paper:** Jed Homer, Nils Sch\"oneberg, [arXiv:2612.02460](https://arxiv.org/abs/2612.02460)
- **Date (UTC):** 2026-12-04T04:50:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8cbbe1799f2b016`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_linked_flow_1step.py`](src/verify_linked_flow_1step.py), [`lean/LinkedFlow1step.lean`](lean/LinkedFlow1step.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jed Homer, Nils Sch\"oneberg ([arXiv:2612.02460](https://arxiv.org/abs/2612.02460), *Linked flows - accelerating flow matching using instantaneous transformations*) study Linked flows - accelerating flow matching using instantaneous transformations.

## Our Verified Contribution

1. **Universal batch NFE reduction proving one-step instantaneous linked-flow sampling across `B` samples saves exact `B * (N - 1)` network evaluations compared to `N`-step (`N >= 1`) flow-matching ODE integration (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linked Flows One-Step Sampling ODE-Evaluation Savings Bound) (Python `0/0/0`, `d8cbbe1799f2b016`):** exact-Q/integer verification.
