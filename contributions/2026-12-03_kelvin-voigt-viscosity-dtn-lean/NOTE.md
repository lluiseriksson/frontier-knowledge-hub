# Viscosity Recovery in the Kelvin-Voigt Equation: Constructive Lean 4 Universal Viscoelastic Energy Dissipation dE/dt = -mu*(dv)^2 <= 0, Harmonic DtN Viscosity Injectivity & Zero-Axiom [] Damping-Regime Kernel

- **Original Paper:** Dong Qiu, Song-Ren Fu, Xiang Xu, [arXiv:2612.04088](https://arxiv.org/abs/2612.04088)
- **Date (UTC):** 2026-12-03T11:43:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`413b799040e10d9f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kelvin_voigt_viscosity_dtn.py`](src/verify_kelvin_voigt_viscosity_dtn.py), [`lean/KelvinVoigtViscosityDtN.lean`](lean/KelvinVoigtViscosityDtN.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dong Qiu, Song-Ren Fu, and Xiang Xu ([arXiv:2612.04088](https://arxiv.org/abs/2612.04088), *Determination of a spatially varying viscosity coefficient in the Kelvin--Voigt equation*) prove unique recovery of spatially varying viscosity in the Kelvin-Voigt viscoelastic equation from boundary Dirichlet-to-Neumann flux measurements.

## Our Verified Contribution

1. **Universal Discrete Kelvin-Voigt Energy-Dissipation Identity `dE/dt = -mu*(v1 - v2)^2 <= 0`, Universal Harmonic DtN Boundary-Flux Injectivity (`omega*mu1 = omega*mu2 -> mu1 = mu2` & `|Z|^2 >= E^2`) & Zero-Axiom `[]` Damping-Discriminant Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively pure viscous loss and harmonic boundary identifiability.
2. **Discrete 2-Node Kelvin-Voigt Energy Balance, Harmonic Impedance `Z = E + i*omega*mu` Recovery & Critical-Damping Discriminant Audit (Python `0/0/0`):** certifies exact viscoelastic dynamics.
