# Evaluation of Helium Cryogenic Plant Integration for Future Quantum Computing Data Centers: Constructive Lean 4 Universal Centralized-Cryo-Plant Scale Crossover (N > F -> F + c_p*N < c_d*N) & Carnot 4K=74 W/W Kernel

- **Original Paper:** Grzegorz Lukasz Tatkowski, Matthew Dubiel, Matthew Ian Hollister, David Kendellen, Benjamin Alldritt et al., [arXiv:2612.04207](https://arxiv.org/abs/2612.04207)
- **Date (UTC):** 2026-12-03T17:02:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2fec6259e0ccc742`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_helium_cryo_qdc.py`](src/verify_helium_cryo_qdc.py), [`lean/HeliumCryoQdc.lean`](lean/HeliumCryoQdc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Grzegorz Lukasz Tatkowski, Matthew Dubiel, Matthew Ian Hollister, David Kendellen, Benjamin Alldritt et al. ([arXiv:2612.04207](https://arxiv.org/abs/2612.04207), *Evaluation of Helium Cryogenic Plant Integration for Future Quantum Computing Data Centers*) evaluate centralized liquid-helium cryogenic plants vs conventional cryocooler precooling for large-scale superconducting quantum data centers.

## Our Verified Contribution

1. **Universal Centralized-Cryo-Plant Scale Crossover (N > F -> F + c_p*N < c_d*N) & Carnot 4K=74 W/W Kernel (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 4K Carnot Work Ratio 74 W/W & Scale Crossover Audit (Python `0/0/0`, `2fec6259e0ccc742`):** exact-Q/integer verification.
