# Majorization Minimax Optimality: A New Analysis Paradigm for Online Resource Allocation: Constructive Lean 4 Universal Two-Bin Majorization Floor Bound proving balanced allocation `(a1, a2)` majorized by `(b1, b2)` (`a1 + a2 = b1 + b2` and `a1 <= b1`) guarantees strictly better worst-case floor `b2 <= a2`

- **Original Paper:** Siddhartha Banerjee, Ramiro N. Deo-Campo Vuong, Robert Kleinberg, [arXiv:2612.04735](https://arxiv.org/abs/2612.04735)
- **Date (UTC):** 2026-12-04T18:59:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bbe2cea6f83e15b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_maj_minimax_ra.py`](src/verify_maj_minimax_ra.py), [`lean/MajMinimaxRa.lean`](lean/MajMinimaxRa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siddhartha Banerjee, Ramiro N. Deo-Campo Vuong, Robert Kleinberg ([arXiv:2612.04735](https://arxiv.org/abs/2612.04735), *Majorization Minimax Optimality: A New Analysis Paradigm for Online Resource Allocation*) study Majorization Minimax Optimality: A New Analysis Paradigm for Online Resource Allocation.

## Our Verified Contribution

1. **Universal Two-Bin Majorization Floor Bound proving balanced allocation `(a1, a2)` majorized by `(b1, b2)` (`a1 + a2 = b1 + b2` and `a1 <= b1`) guarantees strictly better worst-case floor `b2 <= a2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Majorization Minimax Resource-Allocation Two-Coordinate Dominance) (Python `0/0/0`, `bbe2cea6f83e15b9`):** exact-Q/integer verification.
