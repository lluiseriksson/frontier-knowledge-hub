# Bare Oscillator Cutoffs in the Holstein Model: Constructive Lean 4 Universal Geometric Oscillator Partition Identity (1 - r)*Z_N = 1 - r^(N+1), Zero-Axiom [] Nested-Fock Rayleigh--Ritz Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Davis Rens, [arXiv:2612.03342](https://arxiv.org/abs/2612.03342)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf08824a88f7ae7a`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_holstein_oscillator_cutoff.py`](src/verify_holstein_oscillator_cutoff.py), [`lean/HolsteinOscillatorCutoff.lean`](lean/HolsteinOscillatorCutoff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Davis Rens ([arXiv:2612.03342](https://arxiv.org/abs/2612.03342), *Bare Oscillator Cutoffs, Clustering and Thermodynamic Limits in the Holstein Model*) establishes volume-uniform bare-oscillator Fock-cutoff error bounds and exponential clustering in the spinful Holstein model.

## Our Verified Contribution

1. **Universal Geometric Oscillator Partition-Sum Identity (`(1 - r) * geomSum r N = 1 - r^(N+1)` for ALL `N : Nat`), Zero-Axiom `[]` Universal Nested-Fock-Cutoff Rayleigh--Ritz Monotonicity (`V1 ⊆ V2 -> E2 <= E1`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves exact thermal cutoff truncation and variational monotonicity.
2. **Exact-Q 6-Cutoff Boltzmann Partition Tail Audit (Python `0/0/0`):** certifies exact geometric tail convergence.
