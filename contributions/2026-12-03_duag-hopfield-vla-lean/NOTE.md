# DuAG: Dual-Path Hopfield Attention Guidance for Flow-Based Vision-Language-Action Policies: Constructive Lean 4 Universal dual-path guidance reduction proving `v + w1 * g1 + w2 * g2` collapses identically to vanilla flow velocity `v` when both guidance weights vanish (`w1 = 0 ∧ w2 = 0`)

- **Original Paper:** Kwanjoon Park, Kwanyoung Kim, [arXiv:2612.03855](https://arxiv.org/abs/2612.03855)
- **Date (UTC):** 2026-12-04T04:50:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f1db5ad03756b013`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_duag_hopfield_vla.py`](src/verify_duag_hopfield_vla.py), [`lean/DuagHopfieldVla.lean`](lean/DuagHopfieldVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kwanjoon Park, Kwanyoung Kim ([arXiv:2612.03855](https://arxiv.org/abs/2612.03855), *DuAG: Dual-Path Hopfield Attention Guidance for Flow-Based Vision-Language-Action Policies*) study DuAG: Dual-Path Hopfield Attention Guidance for Flow-Based Vision-Language-Action Policies.

## Our Verified Contribution

1. **Universal dual-path guidance reduction proving `v + w1 * g1 + w2 * g2` collapses identically to vanilla flow velocity `v` when both guidance weights vanish (`w1 = 0 ∧ w2 = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DuAG Dual-Path Hopfield Attention Guidance Flow-Velocity Reduction Identity) (Python `0/0/0`, `f1db5ad03756b013`):** exact-Q/integer verification.
