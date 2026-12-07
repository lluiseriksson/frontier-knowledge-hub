# Cycle 1427 — Counting Representations in a Rational Base with Unbounded Digits

- **arXiv ID**: `2612.06707` (`math.NT`)
- **Author**: Mikuláš Zindulka
- **Title**: *Counting representations in a rational base with unbounded digits*

## Key Mathematical Structure
1. **Rational Base Numeration System (`sec:par`)**: For `\beta = p/q > 1` with `\gcd(p, q) = 1`, `b_\beta(\alpha)` counts valid non-leading-zero expansions `\alpha = \sum_{i=0}^j a_i (p/q)^i` (`a_i \in \mathbb{N}_0`, `a_j \ge 1`) in the well-ordered semiring `\mathbb{N}_0[\beta]`.
2. **Full Surjectivity Dichotomy for `1 < \beta < 2` (`thm:main` part 1)**: Whenever `q < p < 2q`, evaluating at `q \beta^j = p^j / q^{j-1}` produces exact equality `b_\beta(q \beta^j) = j + 1` for every `j \ge 0`, proving `b_\beta(\mathbb{N}_0[\beta]) = \mathbb{N}`.
3. **Zero-Density Sparsity for `\beta \ge 2` (`thm:main` part 2)**: Whenever `\beta \ge 2`, `b_\beta(\mathbb{N}_0[\beta]) \cap [1, x]` has asymptotic log size `O(\sqrt{\log x})`, hence natural density zero.

## Exact & Lean Verification Artifacts
- Exact Python verifier (exact integer Diophantine enumeration of `b_\beta(q\beta^j) = j + 1` for `\beta = 3/2, 5/3` and sparse growth check for `\beta = 5/2`, zero float): [verify_rational_base_representations.py](verify_rational_base_representations.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [RationalBaseRepresentations.lean](lean/RationalBaseRepresentations.lean)
