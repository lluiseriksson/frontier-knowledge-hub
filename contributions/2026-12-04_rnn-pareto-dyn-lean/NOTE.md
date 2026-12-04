# A Pareto Front of Control Targets for the Learning Dynamics of Recurrent Neural Networks: Constructive Lean 4 Universal Bi-Objective Pareto Transitivity proving strict dominance `(a1 <= b1 ∧ a2 < b2)` composed with weak dominance `(b1 <= c1 ∧ b2 <= c2)` implies strict dominance `(a1 <= c1 ∧ a2 < c2)`

- **Original Paper:** Lorenzo Livi, Filippo Maria Bianchi, [arXiv:2612.06026](https://arxiv.org/abs/2612.06026)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`367f43f05e7c109d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rnn_pareto_dyn.py`](src/verify_rnn_pareto_dyn.py), [`lean/RnnParetoDyn.lean`](lean/RnnParetoDyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lorenzo Livi, Filippo Maria Bianchi ([arXiv:2612.06026](https://arxiv.org/abs/2612.06026), *A Pareto Front of Control Targets for the Learning Dynamics of Recurrent Neural Networks*) study A Pareto Front of Control Targets for the Learning Dynamics of Recurrent Neural Networks.

## Our Verified Contribution

1. **Universal Bi-Objective Pareto Transitivity proving strict dominance `(a1 <= b1 ∧ a2 < b2)` composed with weak dominance `(b1 <= c1 ∧ b2 <= c2)` implies strict dominance `(a1 <= c1 ∧ a2 < c2)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RNN Control-Target Bi-Objective Pareto Dominance Transitivity) (Python `0/0/0`, `367f43f05e7c109d`):** exact-Q/integer verification.
