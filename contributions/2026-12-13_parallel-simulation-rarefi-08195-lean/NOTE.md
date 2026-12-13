# Parallel simulation of rarefied gas flows on unstructured meshes using the DIG-augmented DSMC method: Constructive Lean 4 Physical Conservation-Dissipation Budget Split

- **Original Paper:** Tao Huang, Liyan Luo, Hong Deng et al., [arXiv:2607.08195](https://arxiv.org/abs/2607.08195)
- **Date (UTC):** 2026-12-13T06:12:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`efa43b2481e5f714`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_parallel_simulation_rarefi_08195.py`](src/verify_parallel_simulation_rarefi_08195.py), [`lean/ParallelSimulationRarefi08195.lean`](lean/ParallelSimulationRarefi08195.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tao Huang, Liyan Luo, Hong Deng et al. ([arXiv:2607.08195](https://arxiv.org/abs/2607.08195), *Parallel simulation of rarefied gas flows on unstructured meshes using the DIG-augmented DSMC method*) present results in physics.comp-ph.

## Our Verified Contribution

1. **Universal Physical Conservation-Dissipation Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `efa43b2481e5f714`):** exact rational/integer verification.
