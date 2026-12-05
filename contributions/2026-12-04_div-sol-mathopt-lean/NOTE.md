# Diversity of Solutions in Mathematical Optimisation: Constructive Lean 4 Universal Pairwise-Diversity Bracket proving minimum, pairwise, and diameter diversity metrics `dMin <= dPair <= dMax` obey `dMin <= dMax` with exact spread split `(dPair - dMin) + (dMax - dPair) = dMax - dMin`

- **Original Paper:** Felix Engelhardt, Christina Büsing, [arXiv:2612.05578](https://arxiv.org/abs/2612.05578)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`78b962f8dd91b3d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_div_sol_mathopt.py`](src/verify_div_sol_mathopt.py), [`lean/DivSolMathopt.lean`](lean/DivSolMathopt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Felix Engelhardt, Christina Büsing ([arXiv:2612.05578](https://arxiv.org/abs/2612.05578), *Diversity of Solutions in Mathematical Optimisation*) study Diversity of Solutions in Mathematical Optimisation.

## Our Verified Contribution

1. **Universal Pairwise-Diversity Bracket proving minimum, pairwise, and diameter diversity metrics `dMin <= dPair <= dMax` obey `dMin <= dMax` with exact spread split `(dPair - dMin) + (dMax - dPair) = dMax - dMin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diverse Mathematical-Optimization Solution-Spread Bracket Law) (Python `0/0/0`, `78b962f8dd91b3d0`):** exact-Q/integer verification.
