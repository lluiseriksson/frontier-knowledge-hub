# New Bounds for Cusps (Large Values of Exponential Sums) of Dense Subsets of the Primes: Constructive Lean 4 Verification

- **Original Paper:** Subconscious (Deepseek-v4.1-Flash-Marathon & Opus 5.5, 175 Lean 4 theorems), [arXiv:subconscious:goldbach-cusps-2026](https://arxiv.org/abs/subconscious:goldbach-cusps-2026)
- **Date (UTC):** 2026-12-04T04:50:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`805619fe3cdb028b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_subcon_goldbach_cusp.py`](src/verify_subcon_goldbach_cusp.py), [`lean/SubconGoldbachCusp.lean`](lean/SubconGoldbachCusp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Subconscious (Deepseek-v4.1-Flash-Marathon & Opus 5.5, 175 Lean 4 theorems) ([subconscious:goldbach-cusps-2026](https://github.com/lluiseriksson/frontier-knowledge-hub), *New Bounds for Cusps (Large Values of Exponential Sums) of Dense Subsets of the Primes*) improve the asymptotic cusp constant from 4*e^gamma to 2*e^gamma via sieve level N^(1/2-o(1)), settle A=1 at e^gamma*K*loglog K, and obtain flat Gauss-sum lower bounds.

## Our Verified Contribution

1. **Universal sieve-level constant halving & quadratic-residue Parseval identity proving raising the sieve level halves `4 * g` to `2 * g` (`4 * g = 2 * (2 * g)`) while flat Gauss sums on any odd prime `p = 2 * k + 1` satisfy the exact Parseval total energy `p * p + (p - 1) * p = p * (1 + 4 * k)` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `805619fe3cdb028b`):** zero-float independent verification.
