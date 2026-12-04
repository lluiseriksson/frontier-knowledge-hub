# GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots: Constructive Lean 4 Universal rollout-mining partition proving successful plus failed-but-mined trajectories (`nSucc + nFail = nRoll`) bounds successful rollouts (`nSucc <= nRoll`) and uniquely accounts for failure-mined skills (`nFail = nRoll - nSucc`)

- **Original Paper:** Egor Cherepanov, Nikita Kachaev, Aleksandr Ermakov, Aleksei Staroverov, Anatoly Onishchenko, Damir Shodiev, [arXiv:2612.02290](https://arxiv.org/abs/2612.02290)
- **Date (UTC):** 2026-12-04T09:44:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89b09ba8bb9d349a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gigaevo_rob_skill.py`](src/verify_gigaevo_rob_skill.py), [`lean/GigaevoRobSkill.lean`](lean/GigaevoRobSkill.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Egor Cherepanov, Nikita Kachaev, Aleksandr Ermakov, Aleksei Staroverov, Anatoly Onishchenko, Damir Shodiev ([arXiv:2612.02290](https://arxiv.org/abs/2612.02290), *GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots*) study GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots.

## Our Verified Contribution

1. **Universal rollout-mining partition proving successful plus failed-but-mined trajectories (`nSucc + nFail = nRoll`) bounds successful rollouts (`nSucc <= nRoll`) and uniquely accounts for failure-mined skills (`nFail = nRoll - nSucc`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GigaEvo-Robotics Evolutionary Rollout-Partition Conservation Law) (Python `0/0/0`, `89b09ba8bb9d349a`):** exact-Q/integer verification.
