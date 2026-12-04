# Sweep #5396 — Analysis and Characterization of the Energy Consumption in an Electric Bus Fleet: Constructive Lean 4 Universal Regenerative-Braking Net-Energy Savings proving positive regenerative recovery `eRegen >= 1` (`eRegen <= eTrac + eHvac`) strictly reduces net battery draw below gross consumption `(eTrac + eHvac) - eRegen < eTrac + eHvac` (`arXiv:2612.05539`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Sammy Jablonski, Benedikt Tepe, Yuqing Zhao, Andreas Jossen ([arXiv:2612.05539](https://arxiv.org/abs/2612.05539))
- **Contribution:** `contributions/2026-12-04_ebus-fleet-ener-lean` (#5232)
- **Verification:** Python `0/0/0` (`58d41143756feaca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Regenerative-Braking Net-Energy Savings proving positive regenerative recovery `eRegen >= 1` (`eRegen <= eTrac + eHvac`) strictly reduces net battery draw below gross consumption `(eTrac + eHvac) - eRegen < eTrac + eHvac` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Electric Bus Fleet Traction-HVAC-Regenerative Energy Balance Bound) (`0/0/0`):** exact arithmetic audit (`58d41143756feaca`).
