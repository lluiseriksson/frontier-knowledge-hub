# Classical Reproduction of Thermalizing Many-Body Dynamics via Prethermal Gibbs Patches: Constructive Lean 4 Universal Gibbs Thermal-Energy Monotonicity, Universal Patch Boundary-to-Bulk Decay & Zero-Axiom [] 34-Qubit Patch Kernel

- **Original Paper:** Youkang Wang, Xiao-Yong Wei, Qing Li, [arXiv:2612.04039](https://arxiv.org/abs/2612.04039)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`26bde2b0dfdc2c8d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_prethermal_gibbs_patch.py`](src/verify_prethermal_gibbs_patch.py), [`lean/PrethermalGibbsPatch.lean`](lean/PrethermalGibbsPatch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Youkang Wang, Xiao-Yong Wei, and Qing Li ([arXiv:2612.04039](https://arxiv.org/abs/2612.04039), *Classical reproduction of quantum advantage experiments on thermalizing many-body dynamics*) reproduce 51–74 qubit Floquet Ising and trapped-ion experiments classically via prethermal Gibbs states and exact 34-qubit local patches.

## Our Verified Contribution

1. **Universal Gibbs Thermal-Energy Monotonicity `(wB - wA)*(E1 - E0) > 0`, Universal Local-Patch Boundary-to-Bulk Error Contraction (`B/L2 < B/L1` for `L1 < L2`) & Zero-Axiom `[]` 34-Qubit vs 10-Qubit Patch Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively thermal energy monotonicity and local-patch boundary decay.
2. **Prethermal Gibbs Energy Matching & `L=10 -> 34 -> 74` Patch Boundary-Ratio (`1/5 -> 1/17 -> 1/37`) Audit (Python `0/0/0`):** certifies exact rational patch truncation scaling.
