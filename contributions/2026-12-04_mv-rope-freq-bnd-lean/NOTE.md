# Revisiting Rotary Frequencies for Multi-View Attention: Constructive Lean 4 Universal Rotary-Pair Head-Dimension Bound proving `kPairs >= 1` complex rotary frequency planes occupying `dHead = 2 * kPairs` satisfy `kPairs < dHead`

- **Original Paper:** Tianhan Xu, Tatsuya Harada, [arXiv:2612.00223](https://arxiv.org/abs/2612.00223)
- **Date (UTC):** 2026-12-04T12:06:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8b9dc50916111b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mv_rope_freq_bnd.py`](src/verify_mv_rope_freq_bnd.py), [`lean/MvRopeFreqBnd.lean`](lean/MvRopeFreqBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianhan Xu, Tatsuya Harada ([arXiv:2612.00223](https://arxiv.org/abs/2612.00223), *Revisiting Rotary Frequencies for Multi-View Attention*) study Revisiting Rotary Frequencies for Multi-View Attention.

## Our Verified Contribution

1. **Universal Rotary-Pair Head-Dimension Bound proving `kPairs >= 1` complex rotary frequency planes occupying `dHead = 2 * kPairs` satisfy `kPairs < dHead` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-View RoPE Frequency-Pair Dimension Conservation) (Python `0/0/0`, `e8b9dc50916111b0`):** exact-Q/integer verification.
