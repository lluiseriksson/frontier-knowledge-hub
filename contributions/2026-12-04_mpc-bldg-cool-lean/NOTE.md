# Learning-based predictive control of the cooling system of a large business center: Constructive Lean 4 Universal Multi-Day HVAC Energy Savings proving lower daily MPC cooling energy `eMpc < eRule` over `D >= 1` summer operating days strictly cuts cumulative electricity `D * eMpc < D * eRule` by exact `D * (eRule - eMpc)`

- **Original Paper:** Enrico Terzi, Tommaso Bonetti, Danilo Saccani, Marcello Farina, Lorenzo Fagiano, Riccardo Scattolini, [arXiv:2612.06214](https://arxiv.org/abs/2612.06214)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c84644e03251c6f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mpc_bldg_cool.py`](src/verify_mpc_bldg_cool.py), [`lean/MpcBldgCool.lean`](lean/MpcBldgCool.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enrico Terzi, Tommaso Bonetti, Danilo Saccani, Marcello Farina, Lorenzo Fagiano, Riccardo Scattolini ([arXiv:2612.06214](https://arxiv.org/abs/2612.06214), *Learning-based predictive control of the cooling system of a large business center*) study Learning-based predictive control of the cooling system of a large business center.

## Our Verified Contribution

1. **Universal Multi-Day HVAC Energy Savings proving lower daily MPC cooling energy `eMpc < eRule` over `D >= 1` summer operating days strictly cuts cumulative electricity `D * eMpc < D * eRule` by exact `D * (eRule - eMpc)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Business-Center Learning-Based MPC Cooling Cumulative Energy Savings) (Python `0/0/0`, `2c84644e03251c6f`):** exact-Q/integer verification.
