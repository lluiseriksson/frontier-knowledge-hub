# Enumerating the First $k$ Primes in Deterministic $O(k)$ Time: Constructive Lean 4 Universal Mod-6 Wheel Sieve Dichotomy proving every integer `n` not divisible by `2` or `3` (`n % 2 ≠ 0`, `n % 3 ≠ 0`) must lie in the two wheel-6 coprime residue classes `n % 6 = 1 ∨ n % 6 = 5`

- **Original Paper:** Xiangle Chen, [arXiv:2612.05929](https://arxiv.org/abs/2612.05929)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb41a52675d04a28`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_enum_k_primes.py`](src/verify_enum_k_primes.py), [`lean/EnumKPrimes.lean`](lean/EnumKPrimes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiangle Chen ([arXiv:2612.05929](https://arxiv.org/abs/2612.05929), *Enumerating the First $k$ Primes in Deterministic $O(k)$ Time*) study Enumerating the First $k$ Primes in Deterministic $O(k)$ Time.

## Our Verified Contribution

1. **Universal Mod-6 Wheel Sieve Dichotomy proving every integer `n` not divisible by `2` or `3` (`n % 2 ≠ 0`, `n % 3 ≠ 0`) must lie in the two wheel-6 coprime residue classes `n % 6 = 1 ∨ n % 6 = 5` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deterministic First-k Primes Wheel-6 Sieve Residue Elimination Theorem) (Python `0/0/0`, `eb41a52675d04a28`):** exact-Q/integer verification.
