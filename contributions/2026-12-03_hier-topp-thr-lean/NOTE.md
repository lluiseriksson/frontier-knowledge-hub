# Keeping More Answers Can Lower Single-Draw Accuracy in Hierarchical Top-p Sampling: Constructive Lean 4 Universal sharp-threshold monotonicity theorem (`3 ≤ d`, `thr(d) = (d - 1) / d`)

- **Original Paper:** Sixian Zeng, [arXiv:2612.03769](https://arxiv.org/abs/2612.03769)
- **Date (UTC):** 2026-12-04T02:33:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d3dd77ede065840`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hier_topp_thr.py`](src/verify_hier_topp_thr.py), [`lean/HierToppThr.lean`](lean/HierToppThr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sixian Zeng ([arXiv:2612.03769](https://arxiv.org/abs/2612.03769), *Keeping More Answers Can Lower Single-Draw Accuracy in Hierarchical Top-p Sampling*) study Keeping More Answers Can Lower Single-Draw Accuracy in Hierarchical Top-p Sampling.

## Our Verified Contribution

1. **Universal sharp-threshold monotonicity theorem (`3 ≤ d`, `thr(d) = (d - 1) / d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hierarchical Top-`p` Sampling: Sharp `1 - 1/d` Reachability Threshold Monotonicity) (Python `0/0/0`, `4d3dd77ede065840`):** exact-Q/integer verification.
