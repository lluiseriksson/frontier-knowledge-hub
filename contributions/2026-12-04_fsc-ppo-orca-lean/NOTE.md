# FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation: Constructive Lean 4 Universal Reciprocal-ORCA Clearance Bound proving that if agent A applies signed normal velocity shift `dA >= halfU` and agent B applies opposing shift `dB >= halfU` with `2 * halfU >= uReq`, their joint relative separation strictly clears the collision cone `uReq <= dA + dB`

- **Original Paper:** Jialin Ying, Guohua Wu, Yihuan Liao, [arXiv:2612.05478](https://arxiv.org/abs/2612.05478)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dab8dbe9f4ff3ca4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fsc_ppo_orca.py`](src/verify_fsc_ppo_orca.py), [`lean/FscPpoOrca.lean`](lean/FscPpoOrca.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jialin Ying, Guohua Wu, Yihuan Liao ([arXiv:2612.05478](https://arxiv.org/abs/2612.05478), *FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation*) study FSC-PPO: Multi-Agent Reinforcement Learning on ORCA Feasible Velocity Sets for Safe Navigation.

## Our Verified Contribution

1. **Universal Reciprocal-ORCA Clearance Bound proving that if agent A applies signed normal velocity shift `dA >= halfU` and agent B applies opposing shift `dB >= halfU` with `2 * halfU >= uReq`, their joint relative separation strictly clears the collision cone `uReq <= dA + dB` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FSC-PPO ORCA Reciprocal Velocity-Correction Safety-Clearance Guarantee) (Python `0/0/0`, `dab8dbe9f4ff3ca4`):** exact-Q/integer verification.
