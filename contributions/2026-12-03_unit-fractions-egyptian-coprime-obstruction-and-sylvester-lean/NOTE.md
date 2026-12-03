# Improved Bounds for Unit Fractions Summing to 1: Constructive Lean 4 Prime/Coprime Egyptian-Free Obstruction, Sylvester Splitting & Zero-Axiom [] Canonical Identities

- **Original Paper:** Huixi Li & Zihan Zhang, [arXiv:2612.04037](https://arxiv.org/abs/2612.04037)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`39db78691ca122b8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_unit_fractions_egyptian.py`](src/verify_unit_fractions_egyptian.py), [`lean/UnitFractionsEgyptian.lean`](lean/UnitFractionsEgyptian.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huixi Li and Zihan Zhang ([arXiv:2612.04037](https://arxiv.org/abs/2612.04037), *Improved Bounds for Unit Fractions*) prove that every subset `A <= {1, ..., N}` satisfying `sum_{n in A} 1/n > exp(sqrt(log log N (log_3 N - log_4 N + C)))` contains a subset whose reciprocals sum to `1` — strictly smaller than every positive power of `log N`.

## Our Verified Contribution

1. **Universal Prime/Coprime Egyptian-Free Obstruction, Sylvester Splitting & Zero-Axiom `[]` Canonical Identities (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** cleared-denominator certification of canonical Egyptian unit-fraction representations of `1` (`{2,3,6}, {2,3,7,42}, {2,4,5,20}, {3,4,5,6,20}`); (b) universal Sylvester-Fibonacci splitting `1/n = 1/(n + 1) + 1/(n*(n + 1))` with strict ordering `n < n + 1 < n*(n + 1)` for all `n >= 2`; and (c) universal coprime-denominator obstruction (`p >= 2, gcd(p, Q) = 1 -> Q + p*R != k*p*Q`), proving NO nonempty subset of distinct primes (whose reciprocal sum diverges `~ log log N`) can EVER sum to `1` or any integer!
2. **1,023-Subset Prime Egyptian-Free Audit & Reciprocal-Sum Growth (Python `0/0/0`):** Exhaustively verifies all `2^{10} - 1 = 1,023` nonempty subsets of primes `<= 29` avoid all integers (with `p_max | den`), checks 9-term odd-only `{3,5,7,9,11,15,35,45,231}` and Sylvester lengths `k = 3..20`, and certifies prime harmonic crossings (`> 1` at `p = 5`, `> 2` at `p = 277`).
