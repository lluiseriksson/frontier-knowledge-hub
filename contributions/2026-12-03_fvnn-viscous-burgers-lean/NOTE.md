# Finite Volume Neural Networks for viscous Burgers equations in a square domain: Constructive Lean 4 Universal N-Cell Finite-Volume Flux Telescoping Conservation & Burgers Rankine-Hugoniot Identity

- **Original Paper:** Gung-Min Gie, Chang-Yeol Jung, Junghwa Kim, [arXiv:2612.02232](https://arxiv.org/abs/2612.02232)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6781a7253f92b2a0`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_fvnn_viscous_burgers.py`](src/verify_fvnn_viscous_burgers.py), [`lean/FvnnViscousBurgers.lean`](lean/FvnnViscousBurgers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gung-Min Gie, Chang-Yeol Jung, Junghwa Kim ([arXiv:2612.02232](https://arxiv.org/abs/2612.02232), *Finite Volume Neural Networks for viscous Burgers equations in a square domain*) construct finite-volume and singular-layer neural networks solving stationary viscous Burgers equations with discrete conservation.

## Our Verified Contribution

1. **Universal N-Cell Finite-Volume Flux Telescoping Conservation & Burgers Rankine-Hugoniot Identity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Control-Volume Flux Telescoping & Shock-Speed Audit (Python `0/0/0`, `6781a7253f92b2a0`):** exact-Q/integer verification.
