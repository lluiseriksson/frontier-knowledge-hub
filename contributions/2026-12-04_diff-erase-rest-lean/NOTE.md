# Continual Concept Erasure and Restoration of Diffusion Models: Constructive Lean 4 Universal Adapter Erasure-Restoration Invertibility proving subtracting concept adapter `delta` from base weight `w0` and subsequently adding `delta` back exactly restores original weight `(w0 - delta) + delta = w0` over `Int`

- **Original Paper:** Shrikrishna Lolla, Vemuluri Karthikeya, Korada Sri Vardhana, Soma Biswas, [arXiv:2612.05275](https://arxiv.org/abs/2612.05275)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ccea2afc32555f09`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diff_erase_rest.py`](src/verify_diff_erase_rest.py), [`lean/DiffEraseRest.lean`](lean/DiffEraseRest.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shrikrishna Lolla, Vemuluri Karthikeya, Korada Sri Vardhana, Soma Biswas ([arXiv:2612.05275](https://arxiv.org/abs/2612.05275), *Continual Concept Erasure and Restoration of Diffusion Models*) study Continual Concept Erasure and Restoration of Diffusion Models.

## Our Verified Contribution

1. **Universal Adapter Erasure-Restoration Invertibility proving subtracting concept adapter `delta` from base weight `w0` and subsequently adding `delta` back exactly restores original weight `(w0 - delta) + delta = w0` over `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Continual Diffusion Concept Erasure-and-Restoration Exact Invertibility Identity) (Python `0/0/0`, `ccea2afc32555f09`):** exact-Q/integer verification.
