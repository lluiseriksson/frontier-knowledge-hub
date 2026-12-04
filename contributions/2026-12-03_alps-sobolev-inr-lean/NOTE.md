# ALPS: Annealed Local Penalties for Efficient Sobolev Regularization on Implicit Neural Representations: Constructive Lean 4 Universal INR-regularization savings proving evaluating annealed local Sobolev penalties on `nLoc < nGlob` points strictly reduces autograd cost across `1 <= B` batches (`B * nLoc < B * nGlob`)

- **Original Paper:** Richard F. M. Lim, Jeová Farias Sales Rocha Neto, [arXiv:2612.02038](https://arxiv.org/abs/2612.02038)
- **Date (UTC):** 2026-12-04T07:16:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`26bc59877cc63ab6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alps_sobolev_inr.py`](src/verify_alps_sobolev_inr.py), [`lean/AlpsSobolevInr.lean`](lean/AlpsSobolevInr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Richard F. M. Lim, Jeová Farias Sales Rocha Neto ([arXiv:2612.02038](https://arxiv.org/abs/2612.02038), *ALPS: Annealed Local Penalties for Efficient Sobolev Regularization on Implicit Neural Representations*) study ALPS: Annealed Local Penalties for Efficient Sobolev Regularization on Implicit Neural Representations.

## Our Verified Contribution

1. **Universal INR-regularization savings proving evaluating annealed local Sobolev penalties on `nLoc < nGlob` points strictly reduces autograd cost across `1 <= B` batches (`B * nLoc < B * nGlob`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ALPS Local Annealed Sobolev-Regularization Collocation Cost Dominance) (Python `0/0/0`, `26bc59877cc63ab6`):** exact-Q/integer verification.
