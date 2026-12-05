# Sloshing Aware Tube MPC with Partial Tightening for Spacecraft Proximity Operations: Constructive Lean 4 Universal Robust Tube-Tightening Margin proving tightening hard docking corridor `cMax` by sloshing disturbance tube `1 <= pad` (`pad < cMax`) yields nominal feasible corridor `1 ≤ cMax - pad`, `cMax - pad < cMax`, and `(cMax - pad) + pad = cMax`.

- **Original Paper:** Omer Burak Iskender, Keck-Voon Ling, José Luis Redondo Gutiérrez, [arXiv:2611.37303](https://arxiv.org/abs/2611.37303)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11bde9be2d9ab02a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slosh_tube_mpc.py`](src/verify_slosh_tube_mpc.py), [`lean/SloshTubeMpc.lean`](lean/SloshTubeMpc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Omer Burak Iskender, Keck-Voon Ling, José Luis Redondo Gutiérrez ([arXiv:2611.37303](https://arxiv.org/abs/2611.37303), *Sloshing Aware Tube MPC with Partial Tightening for Spacecraft Proximity Operations*) study Sloshing Aware Tube MPC with Partial Tightening for Spacecraft Proximity Operations.

## Our Verified Contribution

1. **Universal Robust Tube-Tightening Margin proving tightening hard docking corridor `cMax` by sloshing disturbance tube `1 <= pad` (`pad < cMax`) yields nominal feasible corridor `1 ≤ cMax - pad`, `cMax - pad < cMax`, and `(cMax - pad) + pad = cMax`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sloshing-Aware Spacecraft Tube-MPC Constraint-Tightening Margin Conservation) (Python `0/0/0`, `11bde9be2d9ab02a`):** exact-Q/integer verification.
