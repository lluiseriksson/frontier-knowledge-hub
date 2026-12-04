# Decoder-Predicted Skip Alignment for Multiscale Dynamics with Advection: Constructive Lean 4 Universal Advection-Shift Window Bound proving that when predicted advection displacement `v * dt` stays within skip-alignment window `wMax` (`v * dt <= wMax`), reducing velocity `v' <= v` or step `dt' <= dt` preserves `v' * dt' <= wMax`

- **Original Paper:** Alexander Khrabry, Igor Kaganovich, [arXiv:2612.04779](https://arxiv.org/abs/2612.04779)
- **Date (UTC):** 2026-12-04T18:59:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6065360cb0faf04`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_skip_align_adv.py`](src/verify_skip_align_adv.py), [`lean/SkipAlignAdv.lean`](lean/SkipAlignAdv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Khrabry, Igor Kaganovich ([arXiv:2612.04779](https://arxiv.org/abs/2612.04779), *Decoder-Predicted Skip Alignment for Multiscale Dynamics with Advection*) study Decoder-Predicted Skip Alignment for Multiscale Dynamics with Advection.

## Our Verified Contribution

1. **Universal Advection-Shift Window Bound proving that when predicted advection displacement `v * dt` stays within skip-alignment window `wMax` (`v * dt <= wMax`), reducing velocity `v' <= v` or step `dt' <= dt` preserves `v' * dt' <= wMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Decoder-Predicted Skip Alignment Advection Shift-Window Bound) (Python `0/0/0`, `d6065360cb0faf04`):** exact-Q/integer verification.
