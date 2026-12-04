# Sweep #3852 — GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots: Constructive Lean 4 Universal rollout-mining partition proving successful plus failed-but-mined trajectories (`nSucc + nFail = nRoll`) bounds successful rollouts (`nSucc <= nRoll`) and uniquely accounts for failure-mined skills (`nFail = nRoll - nSucc`) (`arXiv:2612.02290`)

- **Date (UTC):** 2026-12-04T09:44:18Z
- **Original author(s):** Egor Cherepanov, Nikita Kachaev, Aleksandr Ermakov, Aleksei Staroverov, Anatoly Onishchenko, Damir Shodiev ([arXiv:2612.02290](https://arxiv.org/abs/2612.02290))
- **Contribution:** `contributions/2026-12-04_gigaevo-rob-skill-lean` (#3752)
- **Verification:** Python `0/0/0` (`89b09ba8bb9d349a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal rollout-mining partition proving successful plus failed-but-mined trajectories (`nSucc + nFail = nRoll`) bounds successful rollouts (`nSucc <= nRoll`) and uniquely accounts for failure-mined skills (`nFail = nRoll - nSucc`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GigaEvo-Robotics Evolutionary Rollout-Partition Conservation Law) (`0/0/0`):** exact arithmetic audit (`89b09ba8bb9d349a`).
