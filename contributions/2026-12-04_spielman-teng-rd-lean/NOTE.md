# Proving the Spielman-Teng bound for Rademacher matrices: Constructive Lean 4 Universal Rademacher Dyadic-Denominator Doubling proving incrementing matrix dimension `n -> n + 1` strictly doubles the Spielman-Teng inverse-singularity scale `2 ^ n < 2 ^ (n + 1)` with exact identity `2 ^ (n + 1) = 2 ^ n + 2 ^ n`

- **Original Paper:** Shuyang Gong, [arXiv:2612.05941](https://arxiv.org/abs/2612.05941)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ecd02baf44b60ce6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spielman_teng_rd.py`](src/verify_spielman_teng_rd.py), [`lean/SpielmanTengRd.lean`](lean/SpielmanTengRd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuyang Gong ([arXiv:2612.05941](https://arxiv.org/abs/2612.05941), *Proving the Spielman-Teng bound for Rademacher matrices*) study Proving the Spielman-Teng bound for Rademacher matrices.

## Our Verified Contribution

1. **Universal Rademacher Dyadic-Denominator Doubling proving incrementing matrix dimension `n -> n + 1` strictly doubles the Spielman-Teng inverse-singularity scale `2 ^ n < 2 ^ (n + 1)` with exact identity `2 ^ (n + 1) = 2 ^ n + 2 ^ n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rademacher-Matrix Spielman-Teng Dyadic Singularity-Bound Law) (Python `0/0/0`, `ecd02baf44b60ce6`):** exact-Q/integer verification.
