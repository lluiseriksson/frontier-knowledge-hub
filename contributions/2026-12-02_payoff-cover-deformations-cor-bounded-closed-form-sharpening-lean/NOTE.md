# Legal Payoff Deformations of a Marked Equilibrium Cover: UNCONDITIONAL Closed-Form Quadratic Sharpening of Corollary cor:bounded & 7-Player Copy-Gain Audit in Lean 4

- **Original Paper:** Hangkun Hu, [arXiv:2612.01247](https://arxiv.org/abs/2612.01247)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`37bdb7d3f09885a4`), Lean 4.36.0 `5/5` (`0 Classical.choice`)
- **Files:** [`src/verify_payoff_cover_deformations.py`](src/verify_payoff_cover_deformations.py), [`lean/PayoffCoverDeformations.lean`](lean/PayoffCoverDeformations.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hangkun Hu ([arXiv:2612.01247](https://arxiv.org/abs/2612.01247), *Legal Payoff Deformations of a Marked Equilibrium Cover*) proves Proposition `prop:obstruction` (`dim N_{i_0} = (d-1)(m-1)`, `dim T Def(i_0) = d+m-2`), Corollary `cor:bounded` (expressing the bounded-feedback Kodaira–Spencer dimension as `d + m - 2 + #{(j,r) : 0 <= j <= d-2, 1 <= r <= m-1, r <= q, j+r <= R}` and characterizing local versality by `q >= m-1` and `R >= d+m-3`), and Proposition `prop:strict-copy-gain` (7-player normal-rank jump `1 -> 2`, KS rank `4 -> 5`).

## Our Verified Contribution

1. **UNCONDITIONAL EXACT CLOSED-FORM SHARPENING OF `Corollary cor:bounded` (Lean 4):** Evaluates Hu's unevaluated 2D lattice cardinality into an exact closed-form piecewise quadratic identity valid for ALL `d >= 1, m >= 1, q, R : Nat`: setting `U = min(m - 1, min(q, R))` and `s = min(U, R + 1 - d)`,
   `2 * ksNormalCount d m q R = 2 * s * (d - 1) + (U - s) * (2 * R + 1 - U - s)`.
   Also proves `prop:obstruction` dimension additivity `(d+m-2) + (d-1)(m-1) = dm - 1`, the squarefree feedback minimization `l = r + m(j-k)`, `k + l = j + r + (m-1)(j-k)`, the exact local-versality equivalence `ksNormalCount d m q R = (d-1)(m-1) <-> q >= m-1 ∧ R >= d+m-3` (`d, m >= 2`), and the all-`alpha != 0` 7-player determinant rank jump of `prop:strict-copy-gain`.
2. **2,520-Quadruple Lattice & Exact `Fraction` Kodaira–Spencer Rank Audit (Python `0/0/0`):** Checks our closed-form quadratic formula against brute-force 2D lattice enumeration across all `2,520` `(d, m, q, R)` quadruples (`610` versal, `100%` match) and runs exact `Fraction` RREF on the 7-player Kodaira–Spencer matrices for `5` values of `alpha != 0`, confirming `(rho_N, KS) = (1, 4)` vs `(2, 5)`.
