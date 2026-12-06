# amon: A wind farm simulator for blackbox optimization benchmarking: Constructive Lean 4 Optimal-Control Primal-Dual Duality Split

- **Original Paper:** Léon Biner, Joséphine Gobert, Merlin Keller et al., [arXiv:2612.00681](https://arxiv.org/abs/2612.00681)
- **Date (UTC):** 2026-12-06T10:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b36d2a6d194d114`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_amon_wind_farm_simulator_00681.py`](src/verify_amon_wind_farm_simulator_00681.py), [`lean/AmonWindFarmSimulator00681.lean`](lean/AmonWindFarmSimulator00681.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Léon Biner, Joséphine Gobert, Merlin Keller et al. ([arXiv:2612.00681](https://arxiv.org/abs/2612.00681), *amon: A wind farm simulator for blackbox optimization benchmarking*) present results in math.OC.

## Our Verified Contribution

1. **Universal Optimal-Control Primal-Dual Duality Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `9b36d2a6d194d114`):** exact rational/integer verification.
