# The Gelfand Width of the ReLU Atomic Norm Ball in $L^2$: Constructive Lean 4 Universal cross-multiplied exponent theorem proving `1/2 + 3/(2d) > 1/4 + 3/(8d + 12)` holds strictly for EVERY dimension `d >= 1` (exact integer form `d * (2*d + 6) < (d + 3) * (4*d + 6)`)

- **Original Paper:** Tom Winckelman, [arXiv:2612.02485](https://arxiv.org/abs/2612.02485)
- **Date (UTC):** 2026-12-04T04:50:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6b1a13a11562618`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_relu_gelfand_width.py`](src/verify_relu_gelfand_width.py), [`lean/ReluGelfandWidth.lean`](lean/ReluGelfandWidth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tom Winckelman ([arXiv:2612.02485](https://arxiv.org/abs/2612.02485), *The Gelfand Width of the ReLU Atomic Norm Ball in $L^2$*) study The Gelfand Width of the ReLU Atomic Norm Ball in $L^2$.

## Our Verified Contribution

1. **Universal cross-multiplied exponent theorem proving `1/2 + 3/(2d) > 1/4 + 3/(8d + 12)` holds strictly for EVERY dimension `d >= 1` (exact integer form `d * (2*d + 6) < (d + 3) * (4*d + 6)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReLU Atomic-Norm Ball L^2 Gelfand-Width Strict Exponent Improvement) (Python `0/0/0`, `d6b1a13a11562618`):** exact-Q/integer verification.
