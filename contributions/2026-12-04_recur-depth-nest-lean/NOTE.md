# Human-like recursion difficulty without human-like memory constraints: Constructive Lean 4 Universal center-embedding parity proving a depth-`d` balanced recursive clause pair always has even token count `(2 * d) % 2 = 0` and adding one nested clause adds exact `2` tokens (`2 * (d + 1) = 2 * d + 2`)

- **Original Paper:** Yuhan Zhang, Advay Aravind, Andrew Lampinen, Cyn Fang, Edward Gibson, Cory Shain, [arXiv:2612.01176](https://arxiv.org/abs/2612.01176)
- **Date (UTC):** 2026-12-04T09:45:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c694594fa120d6fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_recur_depth_nest.py`](src/verify_recur_depth_nest.py), [`lean/RecurDepthNest.lean`](lean/RecurDepthNest.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuhan Zhang, Advay Aravind, Andrew Lampinen, Cyn Fang, Edward Gibson, Cory Shain ([arXiv:2612.01176](https://arxiv.org/abs/2612.01176), *Human-like recursion difficulty without human-like memory constraints*) study Human-like recursion difficulty without human-like memory constraints.

## Our Verified Contribution

1. **Universal center-embedding parity proving a depth-`d` balanced recursive clause pair always has even token count `(2 * d) % 2 = 0` and adding one nested clause adds exact `2` tokens (`2 * (d + 1) = 2 * d + 2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Center-Embedded Recursion Balanced-Clause Parity Invariant) (Python `0/0/0`, `c694594fa120d6fb`):** exact-Q/integer verification.
