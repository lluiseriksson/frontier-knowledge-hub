# Anomalous Dissipation for Navier-Stokes With Viscosity-Independent Force (hexagon:2612.00440v1, Tao-Zeng-Zhang): Constructive Lean 4.36.0 Inviscid Energy Conservation

- **Original Source:** Tao Tao, Baishu Zeng, Haiqi Zhang, [hexagon:2612.00440v1](https://hexagonmath.org/2612.00440)
- **Date (UTC):** 2026-12-05T16:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd875bb83daa581b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ns_visc_indep_anom_diss.py`](src/verify_ns_visc_indep_anom_diss.py), [`lean/NsViscIndepAnomDiss.lean`](lean/NsViscIndepAnomDiss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Tao Tao, Baishu Zeng, and Haiqi Zhang ([hexagon:2612.00440v1](https://hexagonmath.org/2612.00440), *Anomalous Dissipation for the Navier-Stokes Equations with a Viscosity-Independent Force*) construct solutions exhibiting viscosity-independent turbulent energy dissipation.

## Our Verified Contribution

1. **Universal Inviscid-Limit Anomalous Energy Dissipation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Turbulent-Laminar Dissipation Partition Audit (Python `0/0/0`, `dd875bb83daa581b`):** exact-Q/integer verification.
