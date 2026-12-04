# Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning: Constructive Lean 4 Universal Asynchronous Staleness Conservation proving trajectory generation version `tGen` plus staleness lag `tau` equals learner step `tUpd` (`tGen <= tUpd ∧ tUpd - tGen = tau`)

- **Original Paper:** Xinyu Zhang, [arXiv:2612.00091](https://arxiv.org/abs/2612.00091)
- **Date (UTC):** 2026-12-04T12:06:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e6bc851733c5581`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grad_sched_async.py`](src/verify_grad_sched_async.py), [`lean/GradSchedAsync.lean`](lean/GradSchedAsync.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyu Zhang ([arXiv:2612.00091](https://arxiv.org/abs/2612.00091), *Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning*) study Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning.

## Our Verified Contribution

1. **Universal Asynchronous Staleness Conservation proving trajectory generation version `tGen` plus staleness lag `tau` equals learner step `tUpd` (`tGen <= tUpd ∧ tUpd - tGen = tau`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Async RL Gradient-Staleness Lag Conservation) (Python `0/0/0`, `8e6bc851733c5581`):** exact-Q/integer verification.
