# Autonomous navigation of interconnected tethered drones in a partially known environment with obstacles: Constructive Lean 4 Universal Tether-Chain Reach Conservation proving `n >= 2` interconnected drones linked by `n - 1` tethers of length `L >= 1` have exact maximum reach `(n - 1) * L` obeying `(n - 1) * L + L = n * L` and `(n - 1) * L < n * L`

- **Original Paper:** Michele Bolognini, Danilo Saccani, Fabrizio Cirillo, Lorenzo Fagiano, [arXiv:2612.06188](https://arxiv.org/abs/2612.06188)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0d22da0ac9c842d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tether_drones.py`](src/verify_tether_drones.py), [`lean/TetherDrones.lean`](lean/TetherDrones.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michele Bolognini, Danilo Saccani, Fabrizio Cirillo, Lorenzo Fagiano ([arXiv:2612.06188](https://arxiv.org/abs/2612.06188), *Autonomous navigation of interconnected tethered drones in a partially known environment with obstacles*) study Autonomous navigation of interconnected tethered drones in a partially known environment with obstacles.

## Our Verified Contribution

1. **Universal Tether-Chain Reach Conservation proving `n >= 2` interconnected drones linked by `n - 1` tethers of length `L >= 1` have exact maximum reach `(n - 1) * L` obeying `(n - 1) * L + L = n * L` and `(n - 1) * L < n * L` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Interconnected Tethered-Drone Chain Maximum-Reach Envelope) (Python `0/0/0`, `b0d22da0ac9c842d`):** exact-Q/integer verification.
