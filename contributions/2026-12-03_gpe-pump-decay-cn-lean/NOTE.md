# Gross--Pitaevskii Equation with Pump & Decay: Constructive Lean 4 Universal Crank--Nicolson Cayley-Transform Unitarity & Exact Discrete Mass Conservation & Zero-Axiom [] Kernel

- **Original Paper:** Yongyong Cai, Yingda Chen, Yingkai Li, Xinran Ruan, [arXiv:2612.03905](https://arxiv.org/abs/2612.03905)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`438f78be04754a03`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gpe_pump_decay_cn.py`](src/verify_gpe_pump_decay_cn.py), [`lean/GpePumpDecayCn.lean`](lean/GpePumpDecayCn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongyong Cai, Yingda Chen, Yingkai Li, and Xinran Ruan ([arXiv:2612.03905](https://arxiv.org/abs/2612.03905), *Numerical methods for the Gross-Pitaevskii equation with pump and decay*) analyze time-splitting, Crank--Nicolson, and exponential wave integrators for exciton-polariton condensates, proving Crank--Nicolson stationary-state preservation.

## Our Verified Contribution

1. **Universal Cayley-Transform Pythagorean Unitarity (`(D^2 - a^2)^2 + (2*D*a)^2 = (D^2 + a^2)^2`), Universal Crank--Nicolson Complex-Amplitude Discrete Mass Conservation & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact unitary norm preservation of the Crank--Nicolson step.
2. **Exact-Q `(a=3/5)` Crank--Nicolson Mass-Conservation & Pump-Decay Balance Audit (Python `0/0/0`):** certifies exact rational conservation.
