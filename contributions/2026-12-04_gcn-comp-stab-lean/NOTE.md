# Composite Stability of Graph ConvNets: Constructive Lean 4 Universal Two-Layer Graph-ConvNet Stability Bound proving `d1 <= l1 * eps` and `d2 <= l2 * d1` compose to `d2 <= (l2 * l1) * eps`

- **Original Paper:** Hichem Sahbi, [arXiv:2612.00213](https://arxiv.org/abs/2612.00213)
- **Date (UTC):** 2026-12-04T12:06:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`430c5432b4b94853`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gcn_comp_stab.py`](src/verify_gcn_comp_stab.py), [`lean/GcnCompStab.lean`](lean/GcnCompStab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hichem Sahbi ([arXiv:2612.00213](https://arxiv.org/abs/2612.00213), *Composite Stability of Graph ConvNets*) study Composite Stability of Graph ConvNets.

## Our Verified Contribution

1. **Universal Two-Layer Graph-ConvNet Stability Bound proving `d1 <= l1 * eps` and `d2 <= l2 * d1` compose to `d2 <= (l2 * l1) * eps` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Composite Graph ConvNet Submultiplicative Stability Bound) (Python `0/0/0`, `430c5432b4b94853`):** exact-Q/integer verification.
