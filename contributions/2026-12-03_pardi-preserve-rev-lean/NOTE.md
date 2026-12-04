# PaRDi: Learning to Preserve and Revise with Discrete Diffusion: Constructive Lean 4 Universal edit-locality conservation proving revising only `r <= T` masked image tokens while keeping `T - r` source tokens untouched saves exact `T - r` redundant token regenerations compared to full-canvas regeneration

- **Original Paper:** Haoxiang Cao, Jiajiong Cao, Bao Tang, JiaHao Guo, Shenhui Zhang, Xuanpu Zhang, [arXiv:2612.03638](https://arxiv.org/abs/2612.03638)
- **Date (UTC):** 2026-12-04T04:50:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5aacacc8c87780c9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pardi_preserve_rev.py`](src/verify_pardi_preserve_rev.py), [`lean/PardiPreserveRev.lean`](lean/PardiPreserveRev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoxiang Cao, Jiajiong Cao, Bao Tang, JiaHao Guo, Shenhui Zhang, Xuanpu Zhang ([arXiv:2612.03638](https://arxiv.org/abs/2612.03638), *PaRDi: Learning to Preserve and Revise with Discrete Diffusion*) study PaRDi: Learning to Preserve and Revise with Discrete Diffusion.

## Our Verified Contribution

1. **Universal edit-locality conservation proving revising only `r <= T` masked image tokens while keeping `T - r` source tokens untouched saves exact `T - r` redundant token regenerations compared to full-canvas regeneration (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PaRDi Preserve-and-Revise Discrete Diffusion Token-Preservation Partition) (Python `0/0/0`, `5aacacc8c87780c9`):** exact-Q/integer verification.
