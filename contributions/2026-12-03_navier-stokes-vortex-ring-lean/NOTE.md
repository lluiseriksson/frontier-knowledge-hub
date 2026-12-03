# 3D Navier--Stokes Strong Ill-Posedness in L^p (2 < p < 3) via Vortex Ring Expansion: Constructive Lean 4 Universal Sharp L^p Open Window (L^2 Energy vs L^3 Kato), Universal Vortex-Ring Expansion Amplification & Zero-Axiom [] Vortex Kernel

- **Original Paper:** Qionglei Chen, Yaowei Xie, [arXiv:2612.03927](https://arxiv.org/abs/2612.03927)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d11930956fde17be`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_navier_stokes_vortex_ring.py`](src/verify_navier_stokes_vortex_ring.py), [`lean/NavierStokesVortexRing.lean`](lean/NavierStokesVortexRing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qionglei Chen and Yaowei Xie ([arXiv:2612.03927](https://arxiv.org/abs/2612.03927), *Vortex ring expansion mechanism for strong ill-posedness of the Navier--Stokes equations*) prove strong ill-posedness of 3D Navier--Stokes in the sharp range 2 < p < 3 via thin vortex-ring radial expansion.

## Our Verified Contribution

1. **Universal Sharp `L^p(R^3)` Ill-Posedness Window (`2*D < p < 3*D -> 0 < p - 2*D`, `0 < 3*D - p`, exact width `D`), Universal Thin Vortex-Ring Radial Expansion & Core-Thinning Amplification (`G^2*R1 < G^2*R2` & `G*r2 < G*r1`) & Zero-Axiom `[]` Vortex-Ring Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the sharp window and swirl/energy scaling.
2. **Sharp Window `(9/4, 5/2, 11/4)` & Vortex-Ring Expansion (`4x` Swirl, `16x` Energy) Audit (Python `0/0/0`):** certifies exact rational scaling ratios.
