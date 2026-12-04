# Automated 3D Damage Mapping of Historical Covered Timber Bridges Using Multi-View UAV Imagery: Constructive Lean 4 Universal 3D-Mesh Damage Conservation proving damaged plus intact surface facets `fDmg + fIntact = fTot` satisfy `fDmg <= fTot ∧ fTot - fDmg = fIntact`

- **Original Paper:** Aser M. Eissa, Siqi Chen, Shufan Liu, Shanyue Guan, [arXiv:2612.04619](https://arxiv.org/abs/2612.04619)
- **Date (UTC):** 2026-12-04T18:58:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11131a1a29bd10e3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uav_bridge_3d.py`](src/verify_uav_bridge_3d.py), [`lean/UavBridge3d.lean`](lean/UavBridge3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aser M. Eissa, Siqi Chen, Shufan Liu, Shanyue Guan ([arXiv:2612.04619](https://arxiv.org/abs/2612.04619), *Automated 3D Damage Mapping of Historical Covered Timber Bridges Using Multi-View UAV Imagery*) study Automated 3D Damage Mapping of Historical Covered Timber Bridges Using Multi-View UAV Imagery.

## Our Verified Contribution

1. **Universal 3D-Mesh Damage Conservation proving damaged plus intact surface facets `fDmg + fIntact = fTot` satisfy `fDmg <= fTot ∧ fTot - fDmg = fIntact` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UAV Multi-View 3D Timber-Bridge Damage-Surface Conservation) (Python `0/0/0`, `11131a1a29bd10e3`):** exact-Q/integer verification.
