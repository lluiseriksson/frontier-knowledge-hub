# DR Tulu 2: Scaling Simulated Environments for Deep Research Agents: Constructive Lean 4 Universal simulated-environment cost bound proving replacing live search API rollouts (`cLive`) with cheaper simulated environments (`cSim < cLive`) strictly cuts RL rollout expense across `1 <= R` trajectories (`R * cSim < R * cLive`)

- **Original Paper:** Zijian Chen, Gon\c{c}alo Faria, Jingming Zhuo, Rulin Shao, Shashank Gupta, Dongfu Jiang, [arXiv:2612.02821](https://arxiv.org/abs/2612.02821)
- **Date (UTC):** 2026-12-04T04:51:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3401b59215c8f9cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_drtulu2_sim.py`](src/verify_drtulu2_sim.py), [`lean/Drtulu2Sim.lean`](lean/Drtulu2Sim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zijian Chen, Gon\c{c}alo Faria, Jingming Zhuo, Rulin Shao, Shashank Gupta, Dongfu Jiang ([arXiv:2612.02821](https://arxiv.org/abs/2612.02821), *DR Tulu 2: Scaling Simulated Environments for Deep Research Agents*) study DR Tulu 2: Scaling Simulated Environments for Deep Research Agents.

## Our Verified Contribution

1. **Universal simulated-environment cost bound proving replacing live search API rollouts (`cLive`) with cheaper simulated environments (`cSim < cLive`) strictly cuts RL rollout expense across `1 <= R` trajectories (`R * cSim < R * cLive`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DR-Tulu-2 Simulated Deep-Research RL Rollout Cost Dominance) (Python `0/0/0`, `3401b59215c8f9cf`):** exact-Q/integer verification.
