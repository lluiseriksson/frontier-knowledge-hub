# Analysis and Characterization of the Energy Consumption in an Electric Bus Fleet: Constructive Lean 4 Universal Regenerative-Braking Net-Energy Savings proving positive regenerative recovery `eRegen >= 1` (`eRegen <= eTrac + eHvac`) strictly reduces net battery draw below gross consumption `(eTrac + eHvac) - eRegen < eTrac + eHvac`

- **Original Paper:** Sammy Jablonski, Benedikt Tepe, Yuqing Zhao, Andreas Jossen, [arXiv:2612.05539](https://arxiv.org/abs/2612.05539)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58d41143756feaca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ebus_fleet_ener.py`](src/verify_ebus_fleet_ener.py), [`lean/EbusFleetEner.lean`](lean/EbusFleetEner.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sammy Jablonski, Benedikt Tepe, Yuqing Zhao, Andreas Jossen ([arXiv:2612.05539](https://arxiv.org/abs/2612.05539), *Analysis and Characterization of the Energy Consumption in an Electric Bus Fleet*) study Analysis and Characterization of the Energy Consumption in an Electric Bus Fleet.

## Our Verified Contribution

1. **Universal Regenerative-Braking Net-Energy Savings proving positive regenerative recovery `eRegen >= 1` (`eRegen <= eTrac + eHvac`) strictly reduces net battery draw below gross consumption `(eTrac + eHvac) - eRegen < eTrac + eHvac` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electric Bus Fleet Traction-HVAC-Regenerative Energy Balance Bound) (Python `0/0/0`, `58d41143756feaca`):** exact-Q/integer verification.
