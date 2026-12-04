# Safe Multi-Agent Spacecraft Docking with Control Barrier Functions and Reinforcement Learning: Constructive Lean 4 Universal docking safety-set invariance proving inter-spacecraft separation respecting safe keep-out radius (`dSafe <= dRel`) maintains non-negative barrier value `0 <= dRel - dSafe` and exact distance recovery `dSafe + (dRel - dSafe) = dRel` on `Int`

- **Original Paper:** Selim Olgu Pilav, [arXiv:2612.00011](https://arxiv.org/abs/2612.00011)
- **Date (UTC):** 2026-12-04T07:17:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd15252e103bbd83`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sc_dock_cbf_rl.py`](src/verify_sc_dock_cbf_rl.py), [`lean/ScDockCbfRl.lean`](lean/ScDockCbfRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Selim Olgu Pilav ([arXiv:2612.00011](https://arxiv.org/abs/2612.00011), *Safe Multi-Agent Spacecraft Docking with Control Barrier Functions and Reinforcement Learning*) study Safe Multi-Agent Spacecraft Docking with Control Barrier Functions and Reinforcement Learning.

## Our Verified Contribution

1. **Universal docking safety-set invariance proving inter-spacecraft separation respecting safe keep-out radius (`dSafe <= dRel`) maintains non-negative barrier value `0 <= dRel - dSafe` and exact distance recovery `dSafe + (dRel - dSafe) = dRel` on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Agent Spacecraft-Docking CBF Collision-Avoidance Margin Invariant) (Python `0/0/0`, `cd15252e103bbd83`):** exact-Q/integer verification.
