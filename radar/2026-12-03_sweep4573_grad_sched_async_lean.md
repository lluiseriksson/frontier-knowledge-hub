# Sweep #4573 — Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning: Constructive Lean 4 Universal Asynchronous Staleness Conservation proving trajectory generation version `tGen` plus staleness lag `tau` equals learner step `tUpd` (`tGen <= tUpd ∧ tUpd - tGen = tau`) (`arXiv:2612.00091`)

- **Date (UTC):** 2026-12-04T12:06:30Z
- **Original author(s):** Xinyu Zhang ([arXiv:2612.00091](https://arxiv.org/abs/2612.00091))
- **Contribution:** `contributions/2026-12-04_grad-sched-async-lean` (#4470)
- **Verification:** Python `0/0/0` (`8e6bc851733c5581`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Asynchronous Staleness Conservation proving trajectory generation version `tGen` plus staleness lag `tau` equals learner step `tUpd` (`tGen <= tUpd ∧ tUpd - tGen = tau`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Async RL Gradient-Staleness Lag Conservation) (`0/0/0`):** exact arithmetic audit (`8e6bc851733c5581`).
