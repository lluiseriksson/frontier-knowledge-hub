# Sweep #3701 — Safe Multi-Agent Spacecraft Docking with Control Barrier Functions and Reinforcement Learning: Constructive Lean 4 Universal docking safety-set invariance proving inter-spacecraft separation respecting safe keep-out radius (`dSafe <= dRel`) maintains non-negative barrier value `0 <= dRel - dSafe` and exact distance recovery `dSafe + (dRel - dSafe) = dRel` on `Int` (`arXiv:2612.00011`)

- **Date (UTC):** 2026-12-04T07:17:55Z
- **Original author(s):** Selim Olgu Pilav ([arXiv:2612.00011](https://arxiv.org/abs/2612.00011))
- **Contribution:** `contributions/2026-12-04_sc-dock-cbf-rl-lean` (#3600)
- **Verification:** Python `0/0/0` (`cd15252e103bbd83`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal docking safety-set invariance proving inter-spacecraft separation respecting safe keep-out radius (`dSafe <= dRel`) maintains non-negative barrier value `0 <= dRel - dSafe` and exact distance recovery `dSafe + (dRel - dSafe) = dRel` on `Int` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Multi-Agent Spacecraft-Docking CBF Collision-Avoidance Margin Invariant) (`0/0/0`):** exact arithmetic audit (`cd15252e103bbd83`).
