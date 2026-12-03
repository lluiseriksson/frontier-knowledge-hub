# Gibbs Thermalisation from Random-Regular Energy-Preserving Dynamics: Constructive Lean 4 Universal Bistochastic Purity Contraction 2q(D-q)(p0-p1)^2, Universal Microcanonical Fixed Point & Zero-Axiom [] K4 Thermalisation Kernel

- **Original Paper:** Piotr Ćwikliński, [arXiv:2612.03620](https://arxiv.org/abs/2612.03620)
- **Date (UTC):** 2026-12-03T12:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d06d73d875269e56`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gibbs_microcanonical_thermalisation.py`](src/verify_gibbs_microcanonical_thermalisation.py), [`lean/GibbsMicrocanonicalThermalisation.lean`](lean/GibbsMicrocanonicalThermalisation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Piotr Ćwikliński ([arXiv:2612.03620](https://arxiv.org/abs/2612.03620), *Gibbs Thermalisation from Random-Regular Energy-Preserving Dynamics*) proves rapid microcanonical and Gibbs thermalisation for energy-preserving dynamics on random regular graphs.

## Our Verified Contribution

1. **Universal Bistochastic Purity Contraction `D^2*(p0^2+p1^2) - (p0'^2+p1'^2) = 2*q*(D-q)*(p0-p1)^2 >= 0`, Universal Microcanonical Uniform Fixed Point & Zero-Axiom `[]` `K_4` Regular Spectral Thermalisation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact purity drop and stationary microcanonical invariance.
2. **`K_4` Energy-Shell Random-Regular Mixing, Spectral Gap `lambda = -1/3` & Purity Decay Audit (Python `0/0/0`):** certifies exact geometric convergence to the microcanonical Gibbs shell.
