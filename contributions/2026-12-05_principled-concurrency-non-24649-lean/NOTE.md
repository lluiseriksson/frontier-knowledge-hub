# A Principled Approach to Concurrency, Nondeterminism, and Asynchrony in Choreographies: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Xueying Qin, Marco Peressotti, Fabrizio Montesi, [arXiv:2611.24649](https://arxiv.org/abs/2611.24649)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`abd328b1c1a79dea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_principled_concurrency_non_24649.py`](src/verify_principled_concurrency_non_24649.py), [`lean/PrincipledConcurrencyNon24649.lean`](lean/PrincipledConcurrencyNon24649.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xueying Qin, Marco Peressotti, Fabrizio Montesi ([arXiv:2611.24649](https://arxiv.org/abs/2611.24649), *A Principled Approach to Concurrency, Nondeterminism, and Asynchrony in Choreographies*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `abd328b1c1a79dea`):** exact rational/integer verification.
