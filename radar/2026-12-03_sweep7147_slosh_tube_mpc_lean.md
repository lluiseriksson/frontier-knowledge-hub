# Sweep #7147 — Sloshing Aware Tube MPC with Partial Tightening for Spacecraft Proximity Operations: Constructive Lean 4 Universal Robust Tube-Tightening Margin proving tightening hard docking corridor `cMax` by sloshing disturbance tube `1 <= pad` (`pad < cMax`) yields nominal feasible corridor `1 ≤ cMax - pad`, `cMax - pad < cMax`, and `(cMax - pad) + pad = cMax`. (`arXiv:2611.37303`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Omer Burak Iskender, Keck-Voon Ling, José Luis Redondo Gutiérrez ([arXiv:2611.37303](https://arxiv.org/abs/2611.37303))
- **Contribution:** `contributions/2026-12-04_slosh-tube-mpc-lean` (#6885)
- **Verification:** Python `0/0/0` (`11bde9be2d9ab02a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Robust Tube-Tightening Margin proving tightening hard docking corridor `cMax` by sloshing disturbance tube `1 <= pad` (`pad < cMax`) yields nominal feasible corridor `1 ≤ cMax - pad`, `cMax - pad < cMax`, and `(cMax - pad) + pad = cMax`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sloshing-Aware Spacecraft Tube-MPC Constraint-Tightening Margin Conservation) (`0/0/0`):** exact arithmetic audit (`11bde9be2d9ab02a`).
