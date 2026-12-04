# Powering Sgr A* Infrared and X-ray Flares with Trans-relativistic Plasma Turbulence: Constructive Lean 4 Universal dual-band flare power bound proving simultaneous positive infrared (`1 <= lIR`) and X-ray (`1 <= lX`) emission yields total radiative flare power strictly above each band (`lIR < lIR + lX ∧ lX < lIR + lX`)

- **Original Paper:** Evgeny A. Gorbunov, Hayley West, Amelia M. Hankla, Braden Seefeldt-Gail, Alexander Philippov, Sebastiano Daniel von Fellenberg, [arXiv:2612.00168](https://arxiv.org/abs/2612.00168)
- **Date (UTC):** 2026-12-04T07:17:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fbad40452d97cd4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sgra_turb_flares.py`](src/verify_sgra_turb_flares.py), [`lean/SgraTurbFlares.lean`](lean/SgraTurbFlares.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Evgeny A. Gorbunov, Hayley West, Amelia M. Hankla, Braden Seefeldt-Gail, Alexander Philippov, Sebastiano Daniel von Fellenberg ([arXiv:2612.00168](https://arxiv.org/abs/2612.00168), *Powering Sgr A* Infrared and X-ray Flares with Trans-relativistic Plasma Turbulence*) study Powering Sgr A* Infrared and X-ray Flares with Trans-relativistic Plasma Turbulence.

## Our Verified Contribution

1. **Universal dual-band flare power bound proving simultaneous positive infrared (`1 <= lIR`) and X-ray (`1 <= lX`) emission yields total radiative flare power strictly above each band (`lIR < lIR + lX ∧ lX < lIR + lX`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sagittarius A* Trans-Relativistic Turbulence Multi-Band Flare Budget) (Python `0/0/0`, `fbad40452d97cd4b`):** exact-Q/integer verification.
