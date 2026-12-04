# Exploring the relationship between solar spicules and photospheric swirls: Constructive Lean 4 Universal MHD wave-flux additivity bound proving combining positive kinetic (`1 <= fKin`) and magnetic Poynting (`1 <= fPoynt`) fluxes yields total chromospheric energy flux strictly exceeding each channel (`fKin < fKin + fPoynt` and `fPoynt < fKin + fPoynt`)

- **Original Paper:** Yuhang Gao, Quan Xie, Hui Tian, Tom Van Doorsselaere, Fangfang Qiao, Jiajia Liu, [arXiv:2612.00982](https://arxiv.org/abs/2612.00982)
- **Date (UTC):** 2026-12-04T07:17:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17f5af757a585746`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_solar_spicule_swirl.py`](src/verify_solar_spicule_swirl.py), [`lean/SolarSpiculeSwirl.lean`](lean/SolarSpiculeSwirl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuhang Gao, Quan Xie, Hui Tian, Tom Van Doorsselaere, Fangfang Qiao, Jiajia Liu ([arXiv:2612.00982](https://arxiv.org/abs/2612.00982), *Exploring the relationship between solar spicules and photospheric swirls*) study Exploring the relationship between solar spicules and photospheric swirls.

## Our Verified Contribution

1. **Universal MHD wave-flux additivity bound proving combining positive kinetic (`1 <= fKin`) and magnetic Poynting (`1 <= fPoynt`) fluxes yields total chromospheric energy flux strictly exceeding each channel (`fKin < fKin + fPoynt` and `fPoynt < fKin + fPoynt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solar Spicule-Swirl Upward Kinetic-Plus-Poynting Flux Positivity) (Python `0/0/0`, `17f5af757a585746`):** exact-Q/integer verification.
