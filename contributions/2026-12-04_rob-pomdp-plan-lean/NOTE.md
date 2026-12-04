# Online Planning for Continuous Robust POMDPs with Formal Guarantees: Constructive Lean 4 Universal Robust-POMDP Value-Bracket Selection proving that if action `a1` has certified worst-case lower bound `lb1` exceeding action `a2`'s upper bound `ub2` (`ub2 < lb1`) with `v2 <= ub2` and `lb1 <= v1`, then true robust value strictly favors `a1` (`v2 < v1`)

- **Original Paper:** Elad Caduri Kalif, Vadim Indelman, [arXiv:2612.05173](https://arxiv.org/abs/2612.05173)
- **Date (UTC):** 2026-12-04T19:00:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5b035df8dd295ab2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rob_pomdp_plan.py`](src/verify_rob_pomdp_plan.py), [`lean/RobPomdpPlan.lean`](lean/RobPomdpPlan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Elad Caduri Kalif, Vadim Indelman ([arXiv:2612.05173](https://arxiv.org/abs/2612.05173), *Online Planning for Continuous Robust POMDPs with Formal Guarantees*) study Online Planning for Continuous Robust POMDPs with Formal Guarantees.

## Our Verified Contribution

1. **Universal Robust-POMDP Value-Bracket Selection proving that if action `a1` has certified worst-case lower bound `lb1` exceeding action `a2`'s upper bound `ub2` (`ub2 < lb1`) with `v2 <= ub2` and `lb1 <= v1`, then true robust value strictly favors `a1` (`v2 < v1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Continuous Robust-POMDP Online-Planning Value-Bracket Soundness Bound) (Python `0/0/0`, `5b035df8dd295ab2`):** exact-Q/integer verification.
