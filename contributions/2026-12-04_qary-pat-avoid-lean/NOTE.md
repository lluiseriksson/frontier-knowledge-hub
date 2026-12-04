# A General Procedure for Pattern Avoidance in Constrained $q$-ary Words: Constructive Lean 4 Universal q-ary Word-Space Growth proving for every alphabet size `q >= 2` and length `n`, extending words by one symbol strictly enlarges the ambient language `q ^ n < q ^ (n + 1)`

- **Original Paper:** Antonio Bernini, Stefano Bilotta, Elisa Pergola, [arXiv:2612.05773](https://arxiv.org/abs/2612.05773)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80e003b6001d4723`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qary_pat_avoid.py`](src/verify_qary_pat_avoid.py), [`lean/QaryPatAvoid.lean`](lean/QaryPatAvoid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antonio Bernini, Stefano Bilotta, Elisa Pergola ([arXiv:2612.05773](https://arxiv.org/abs/2612.05773), *A General Procedure for Pattern Avoidance in Constrained $q$-ary Words*) study A General Procedure for Pattern Avoidance in Constrained $q$-ary Words.

## Our Verified Contribution

1. **Universal q-ary Word-Space Growth proving for every alphabet size `q >= 2` and length `n`, extending words by one symbol strictly enlarges the ambient language `q ^ n < q ^ (n + 1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Constrained q-ary Word Ambient Cardinality Strict Growth) (Python `0/0/0`, `80e003b6001d4723`):** exact-Q/integer verification.
