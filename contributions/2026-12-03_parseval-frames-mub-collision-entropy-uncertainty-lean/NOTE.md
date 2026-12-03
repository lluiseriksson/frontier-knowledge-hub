# Entropic Uncertainty Relations in Bases & Frames: Constructive Lean 4 Universal Cauchy-Schwarz Collision Bound, 4D Hadamard MUB & 2D Tight Parseval Identities

- **Original Paper:** Jesni Shamsul Shaari, Rinie N. M. Nasir & Stefano Mancini, [arXiv:2612.01263](https://arxiv.org/abs/2612.01263)
- **Date (UTC):** 2026-12-03T02:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1665bff8dc0102ea`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_parseval_entropic_uncertainty.py`](src/verify_parseval_entropic_uncertainty.py), [`lean/ParsevalEntropicUncertainty.lean`](lean/ParsevalEntropicUncertainty.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jesni Shamsul Shaari, Rinie N. M. Nasir, and Stefano Mancini ([arXiv:2612.01263](https://arxiv.org/abs/2612.01263), *Entropic Uncertainty Relations from Representations in Bases and Frames*) prove entropic uncertainty relations for pairs of Parseval `g`-frames in `D`-dimensional Hilbert spaces, with maximal uncertainty attained iff the frames are block mutually unbiased.

## Our Verified Contribution

1. **Universal Collision-Entropy Lower Bound, 4D Hadamard MUB & 2D Tight Parseval Frame Identities (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) for EVERY finite frame weight vector `ps : List Int` of size `M`, `(∑ ps)^2 <= M * ∑ ps_k^2` via an explicit sum-of-pairwise-squares identity (exact Renyi-2 / collision-entropy lower bound); (b) exact 4D Hadamard MUB Parseval identity `(x+y+z+w)^2 + (x-y+z-w)^2 + (x+y-z-w)^2 + (x-y-z+w)^2 = 4(x^2+y^2+z^2+w^2)`; and (c) exact 2D 4-vector redundancy-2 tight Parseval frame identity `2x^2 + 2y^2 + (x+y)^2 + (x-y)^2 = 4(x^2+y^2)`.
2. **254-Check 4D Hadamard-MUB & 2D Tight-Frame Audit (Python `0/0/0`):** Audits 134 4D nonzero integer state vectors for exact Born normalization, Cauchy–Schwarz collision bounds, and `c_1 + c_2 <= 1 + 1/D = 5/4`, plus 120 2D 4-vector Parseval frame checks.
