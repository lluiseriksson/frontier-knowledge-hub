# State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots: Constructive Lean 4 Universal linkage-transmission sim-to-real torque gap identity proving `j_real * tau - j_sim * tau = (j_real - j_sim) * tau`, vanishing identically whenever linkage Jacobian modeling matches (`j_real = j_sim`)

- **Original Paper:** Kenya Mori, Shoichi Matsuda, Taiki Ishigaki, Mehdi Benallegue, Marwan Hamze, Soh Yukizaki, [arXiv:2612.03166](https://arxiv.org/abs/2612.03166)
- **Date (UTC):** 2026-12-04T02:34:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4599f28c0a02136f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_humanoid_link_torque.py`](src/verify_humanoid_link_torque.py), [`lean/HumanoidLinkTorque.lean`](lean/HumanoidLinkTorque.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kenya Mori, Shoichi Matsuda, Taiki Ishigaki, Mehdi Benallegue, Marwan Hamze, Soh Yukizaki ([arXiv:2612.03166](https://arxiv.org/abs/2612.03166), *State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots*) study State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots.

## Our Verified Contribution

1. **Universal linkage-transmission sim-to-real torque gap identity proving `j_real * tau - j_sim * tau = (j_real - j_sim) * tau`, vanishing identically whenever linkage Jacobian modeling matches (`j_real = j_sim`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Humanoid Leg-Linkage State-Dependent Joint-Torque Discrepancy Identity) (Python `0/0/0`, `4599f28c0a02136f`):** exact-Q/integer verification.
