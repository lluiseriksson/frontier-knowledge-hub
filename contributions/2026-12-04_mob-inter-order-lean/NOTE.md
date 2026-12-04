# Deterministic and Probabilistic Spatio-Temporal Interaction Order Prediction from Human Mobility: Constructive Lean 4 Universal Mobility-Order Causal Transitivity proving ordered encounter timestamps `t1 <= t2` and `t2 <= t3` satisfy `t1 <= t3` and exact additive elapsed-interval decomposition `(t3 - t2) + (t2 - t1) = t3 - t1`

- **Original Paper:** Jing Li, Abed Matinpour, Manos Papagelis, [arXiv:2612.04908](https://arxiv.org/abs/2612.04908)
- **Date (UTC):** 2026-12-04T18:59:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9079313c2d6975dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mob_inter_order.py`](src/verify_mob_inter_order.py), [`lean/MobInterOrder.lean`](lean/MobInterOrder.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jing Li, Abed Matinpour, Manos Papagelis ([arXiv:2612.04908](https://arxiv.org/abs/2612.04908), *Deterministic and Probabilistic Spatio-Temporal Interaction Order Prediction from Human Mobility*) study Deterministic and Probabilistic Spatio-Temporal Interaction Order Prediction from Human Mobility.

## Our Verified Contribution

1. **Universal Mobility-Order Causal Transitivity proving ordered encounter timestamps `t1 <= t2` and `t2 <= t3` satisfy `t1 <= t3` and exact additive elapsed-interval decomposition `(t3 - t2) + (t2 - t1) = t3 - t1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spatio-Temporal Human-Mobility Interaction-Order Causal Transitivity) (Python `0/0/0`, `9079313c2d6975dd`):** exact-Q/integer verification.
