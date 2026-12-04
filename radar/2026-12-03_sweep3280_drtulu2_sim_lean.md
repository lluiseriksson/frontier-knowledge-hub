# Sweep #3280 — DR Tulu 2: Scaling Simulated Environments for Deep Research Agents: Constructive Lean 4 Universal simulated-environment cost bound proving replacing live search API rollouts (`cLive`) with cheaper simulated environments (`cSim < cLive`) strictly cuts RL rollout expense across `1 <= R` trajectories (`R * cSim < R * cLive`) (`arXiv:2612.02821`)

- **Date (UTC):** 2026-12-04T04:51:36Z
- **Original author(s):** Zijian Chen, Gon\c{c}alo Faria, Jingming Zhuo, Rulin Shao, Shashank Gupta, Dongfu Jiang ([arXiv:2612.02821](https://arxiv.org/abs/2612.02821))
- **Contribution:** `contributions/2026-12-03_drtulu2-sim-lean` (#3189)
- **Verification:** Python `0/0/0` (`3401b59215c8f9cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal simulated-environment cost bound proving replacing live search API rollouts (`cLive`) with cheaper simulated environments (`cSim < cLive`) strictly cuts RL rollout expense across `1 <= R` trajectories (`R * cSim < R * cLive`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DR-Tulu-2 Simulated Deep-Research RL Rollout Cost Dominance) (`0/0/0`):** exact arithmetic audit (`3401b59215c8f9cf`).
