# STAR: Sensing Transport Across Regions for Robotic Gas Source Localization: Constructive Lean 4 Universal Regional Plume Mass-Balance proving that when boundary gas outflow `jOut` strictly exceeds boundary inflow `jIn` under steady concentration (`jIn + qSrc = jOut`), an internal gas source `qSrc = jOut - jIn >= 1` must exist inside the region

- **Original Paper:** Mengsheng Wang, Quanqi Zheng, Lei Chen, [arXiv:2612.05331](https://arxiv.org/abs/2612.05331)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0e74ec306b8516f3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_star_gas_loc.py`](src/verify_star_gas_loc.py), [`lean/StarGasLoc.lean`](lean/StarGasLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengsheng Wang, Quanqi Zheng, Lei Chen ([arXiv:2612.05331](https://arxiv.org/abs/2612.05331), *STAR: Sensing Transport Across Regions for Robotic Gas Source Localization*) study STAR: Sensing Transport Across Regions for Robotic Gas Source Localization.

## Our Verified Contribution

1. **Universal Regional Plume Mass-Balance proving that when boundary gas outflow `jOut` strictly exceeds boundary inflow `jIn` under steady concentration (`jIn + qSrc = jOut`), an internal gas source `qSrc = jOut - jIn >= 1` must exist inside the region (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (STAR Robotic Gas-Source Localization Regional Flux Mass-Balance Law) (Python `0/0/0`, `0e74ec306b8516f3`):** exact-Q/integer verification.
