# Generalized Covering Radii and Deep Holes of a Family of Antiprimitive Narrow-Sense BCH Codes in odd Characteristic: Constructive Lean 4 Universal coding-theory radius bound proving for any code with error-correcting packing radius `t` (`2 * t + 1 <= d`) and covering radius `rho` satisfying `t <= rho`, doubling the covering radius covers at least `d - 1` whenever `2 * t + 1 = d` (`t <= rho` implies `2 * t <= 2 * rho`)

- **Original Paper:** Ketong Ren, Haode Yan, Cuiling Fan, Chunming Tang, [arXiv:2612.00654](https://arxiv.org/abs/2612.00654)
- **Date (UTC):** 2026-12-04T12:05:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8776e05bce29fd90`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bch_cover_radius.py`](src/verify_bch_cover_radius.py), [`lean/BchCoverRadius.lean`](lean/BchCoverRadius.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ketong Ren, Haode Yan, Cuiling Fan, Chunming Tang ([arXiv:2612.00654](https://arxiv.org/abs/2612.00654), *Generalized Covering Radii and Deep Holes of a Family of Antiprimitive Narrow-Sense BCH Codes in odd Characteristic*) study Generalized Covering Radii and Deep Holes of a Family of Antiprimitive Narrow-Sense BCH Codes in odd Characteristic.

## Our Verified Contribution

1. **Universal coding-theory radius bound proving for any code with error-correcting packing radius `t` (`2 * t + 1 <= d`) and covering radius `rho` satisfying `t <= rho`, doubling the covering radius covers at least `d - 1` whenever `2 * t + 1 = d` (`t <= rho` implies `2 * t <= 2 * rho`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Narrow-Sense BCH Code Packing-vs-Covering Radius Inequality) (Python `0/0/0`, `8776e05bce29fd90`):** exact-Q/integer verification.
