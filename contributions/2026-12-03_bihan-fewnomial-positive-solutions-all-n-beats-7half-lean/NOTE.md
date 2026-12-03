# Polynomial Systems with C(n + k, n) Positive Solutions: Constructive Lean 4 All-n >= 3 Inductive Proof C(2n, n)^2 > 7^n, Pascal Positivity & Descartes Sharpness

- **Original Paper:** Frederic Bihan, [arXiv:2612.02674](https://arxiv.org/abs/2612.02674)
- **Date (UTC):** 2026-12-03T04:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1ed6313d4a1473a2`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_bihan_fewnomial_positive_roots.py`](src/verify_bihan_fewnomial_positive_roots.py), [`lean/BihanFewnomialPositiveRoots.lean`](lean/BihanFewnomialPositiveRoots.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Frederic Bihan ([arXiv:2612.02674](https://arxiv.org/abs/2612.02674), *Polynomial systems with `C(n + k, n)` positive solutions*) constructs via Viro's patchworking and alternating-sign Vandermonde matrices real polynomial systems of `n` equations in `n` variables supported on `n + k + 1` monomials with exactly `C(n + k, n)` nondegenerate positive solutions, improving `7^{n/2}` to `C(2n, n)` at `k = n`.

## Our Verified Contribution

1. **Unconditional All-`n >= 3` Inductive Proof `C(2n, n)^2 > 7^n`, Pascal Positivity & Descartes Alternation (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively from scratch in Lean 4 core (proving Pascal symmetry and central-binomial recurrence `(n + 1)*C(2(n+1), n+1) = 2*(2n + 1)*C(2n, n)` along the way!): (a) **UNCONDITIONAL ALL-`n >= 3` PROOF** that `7^n < C(2n, n)^2` (sharp threshold: fails at `n = 2` since `36 < 49`, succeeds at `n = 3` since `400 > 343`, and propagates via `4*(2n + 1)^2 > 7*(n + 1)^2` for all `n >= 1`!); (b) `binom(n + k, n) >= 1` and `binom(n + 1, n) = n + 1` for all `n, k`; and (c) exact Descartes alternating-sign cubic factorization `(x - a)(x - b)(x - c)` for all `a, b, c > 0`.
2. **Exact Alternating-Sign Vandermonde Determinant, Pascal & Descartes Audit (Python `0/0/0`):** Verifies `C(2n, n)^2 > 7^n` for `n = 3..25`, `100` Pascal grid identities, `8` univariate Descartes sharpness systems (`k = 1..8`), and `5` exact alternating-sign Vandermonde determinants over `Q`.
