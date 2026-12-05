# Gait Synthesis for Bioinspired Soft Slender Robotic Locomotion: Constructive Lean 4 Universal Inextensible Rod-Discretization Conservation proving halving segment arc length from `2 * ds` to `ds` while doubling segment count from `n` to `2 * n` preserves exact total slender-body length `n * (2 * ds) = (2 * n) * ds`

- **Original Paper:** Vaughn Gzenda, Robin Chhabra, [arXiv:2612.06272](https://arxiv.org/abs/2612.06272)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b417b152b8e5e492`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_soft_slend_gait.py`](src/verify_soft_slend_gait.py), [`lean/SoftSlendGait.lean`](lean/SoftSlendGait.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vaughn Gzenda, Robin Chhabra ([arXiv:2612.06272](https://arxiv.org/abs/2612.06272), *Gait Synthesis for Bioinspired Soft Slender Robotic Locomotion*) study Gait Synthesis for Bioinspired Soft Slender Robotic Locomotion.

## Our Verified Contribution

1. **Universal Inextensible Rod-Discretization Conservation proving halving segment arc length from `2 * ds` to `ds` while doubling segment count from `n` to `2 * n` preserves exact total slender-body length `n * (2 * ds) = (2 * n) * ds` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bioinspired Soft Slender Robot Inextensible Arc-Length Refinement Conservation) (Python `0/0/0`, `b417b152b8e5e492`):** exact-Q/integer verification.
