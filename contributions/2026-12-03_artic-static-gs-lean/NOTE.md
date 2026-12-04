# Articulating Static Splats: Skill-Evolving Agents for Parameterized 3DGS via Replay-based Policy Improvement: Constructive Lean 4 Universal kinematic-articulation equivalence proving parameterizing a static 0-DOF splat with `r` revolute and `p` prismatic joints yields controllable articulation (`1 <= r + p`) IFF at least one joint is active (`1 <= r ∨ 1 <= p`)

- **Original Paper:** Ruoyu Wu, Beier Wang, Zhongju Wang, Junyan Wang, Yawen Chen, Anton van den Hengel, [arXiv:2612.03233](https://arxiv.org/abs/2612.03233)
- **Date (UTC):** 2026-12-04T04:51:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`995adafb2658f5cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_artic_static_gs.py`](src/verify_artic_static_gs.py), [`lean/ArticStaticGs.lean`](lean/ArticStaticGs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruoyu Wu, Beier Wang, Zhongju Wang, Junyan Wang, Yawen Chen, Anton van den Hengel ([arXiv:2612.03233](https://arxiv.org/abs/2612.03233), *Articulating Static Splats: Skill-Evolving Agents for Parameterized 3DGS via Replay-based Policy Improvement*) study Articulating Static Splats: Skill-Evolving Agents for Parameterized 3DGS via Replay-based Policy Improvement.

## Our Verified Contribution

1. **Universal kinematic-articulation equivalence proving parameterizing a static 0-DOF splat with `r` revolute and `p` prismatic joints yields controllable articulation (`1 <= r + p`) IFF at least one joint is active (`1 <= r ∨ 1 <= p`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Articulating Static 3DGS Assets Kinematic-Joint Degree-of-Freedom Upgrade) (Python `0/0/0`, `995adafb2658f5cd`):** exact-Q/integer verification.
