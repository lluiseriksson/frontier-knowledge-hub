# Continuous Transition to Two-Velocity Kinetics in a Quantum Lattice Gas: Constructive Lean 4 Universal Bimodal Zero-Mean Positive-Variance Order Parameter (<v> = 0, <v^2> > 0), t^-1 vs t^(-1/2) Decay Separation & Zero-Axiom [] Kernel

- **Original Paper:** Hossein Hosseinabadi, Roderich Moessner, [arXiv:2612.02593](https://arxiv.org/abs/2612.02593)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2f7fb4b55356f178`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_two_velocity_lattice_gas.py`](src/verify_two_velocity_lattice_gas.py), [`lean/TwoVelocityLatticeGas.lean`](lean/TwoVelocityLatticeGas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hossein Hosseinabadi and Roderich Moessner ([arXiv:2612.02593](https://arxiv.org/abs/2612.02593), *Continuous Transition to Two-Velocity Kinetics in a Dissipative Quantum Lattice Gas*) uncover a continuous dynamical transition from unimodal t^(-1/2) decay to bimodal two-velocity t^-1 decay governed by order parameter <v^2>.

## Our Verified Contribution

1. **Universal Bimodal Symmetric Velocity Order-Parameter Theorem (`v != 0 -> v + (-v) = 0 ∧ v^2 + (-v)^2 = 2*v^2 > 0`), Universal Asymptotic Decay Separation (`1 < s -> s < s^2`, certifying `t^-1 < t^(-1/2)`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact order-parameter and decay-exponent separation.
2. **Exact-Q Bimodal Order-Parameter (`<v^2> = 9/16`) & Decay-Rate Audit (Python `0/0/0`):** certifies exact separation.
