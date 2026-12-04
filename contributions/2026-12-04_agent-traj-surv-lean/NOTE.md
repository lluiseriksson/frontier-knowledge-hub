# A Survey for LLM Agent Trajectory Analysis: From Failure Attribution to Enhancement: Constructive Lean 4 Universal Trajectory-Enhancement Accounting proving converting `k >= 1` (`k <= nFail`) attributed failure trajectories into successes strictly lifts success count `nSucc < nSucc + k` while conserving total episode count `(nSucc + k) + (nFail - k) = nSucc + nFail`

- **Original Paper:** Junjie Wang, Yawen Wang, Mengzhuo Chen, Xiaofei Xie, Chunyang Chen, Fangwen Mu, Zhe Liu, Qing Wang, [arXiv:2612.05702](https://arxiv.org/abs/2612.05702)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`29d68f5905da8dfa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agent_traj_surv.py`](src/verify_agent_traj_surv.py), [`lean/AgentTrajSurv.lean`](lean/AgentTrajSurv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junjie Wang, Yawen Wang, Mengzhuo Chen, Xiaofei Xie, Chunyang Chen, Fangwen Mu, Zhe Liu, Qing Wang ([arXiv:2612.05702](https://arxiv.org/abs/2612.05702), *A Survey for LLM Agent Trajectory Analysis: From Failure Attribution to Enhancement*) study A Survey for LLM Agent Trajectory Analysis: From Failure Attribution to Enhancement.

## Our Verified Contribution

1. **Universal Trajectory-Enhancement Accounting proving converting `k >= 1` (`k <= nFail`) attributed failure trajectories into successes strictly lifts success count `nSucc < nSucc + k` while conserving total episode count `(nSucc + k) + (nFail - k) = nSucc + nFail` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Agent Trajectory Failure-Attribution Enhancement Conservation) (Python `0/0/0`, `29d68f5905da8dfa`):** exact-Q/integer verification.
