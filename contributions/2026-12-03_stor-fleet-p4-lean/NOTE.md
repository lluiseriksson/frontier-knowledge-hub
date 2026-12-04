# Resource Adequacy with Renewables and Storage -- Part IV: Storage Fleets, Coupled Reservoirs, and Fuel Security: Constructive Lean 4 Universal adequacy-reserve conservation proving whenever coupled storage plus secure fuel reserves meet peak demand (`lPeak <= sBatt + sFuel`), peak load plus adequacy margin recovers total firm capacity

- **Original Paper:** Philip Q. Hanser, [arXiv:2612.01859](https://arxiv.org/abs/2612.01859)
- **Date (UTC):** 2026-12-04T07:17:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`651328d6a0d29967`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stor_fleet_p4.py`](src/verify_stor_fleet_p4.py), [`lean/StorFleetP4.lean`](lean/StorFleetP4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Philip Q. Hanser ([arXiv:2612.01859](https://arxiv.org/abs/2612.01859), *Resource Adequacy with Renewables and Storage -- Part IV: Storage Fleets, Coupled Reservoirs, and Fuel Security*) study Resource Adequacy with Renewables and Storage -- Part IV: Storage Fleets, Coupled Reservoirs, and Fuel Security.

## Our Verified Contribution

1. **Universal adequacy-reserve conservation proving whenever coupled storage plus secure fuel reserves meet peak demand (`lPeak <= sBatt + sFuel`), peak load plus adequacy margin recovers total firm capacity (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Resource Adequacy Part IV Coupled Storage-and-Fuel Reserve Margin Conservation) (Python `0/0/0`, `651328d6a0d29967`):** exact-Q/integer verification.
