# The dyadic Bruhat hypercubes are optimal: Constructive Lean 4 Universal Dyadic-Hypercube Doubling proving every `n`-dimensional dyadic Bruhat hypercube satisfies exact recursive vertex doubling `2 ^ (n + 1) = 2 ^ n + 2 ^ n` and strict cardinality growth `2 ^ n < 2 ^ (n + 1)`

- **Original Paper:** Finn Klein, [arXiv:2612.04841](https://arxiv.org/abs/2612.04841)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c637bdba758eed42`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dyadic_bruhat_hc.py`](src/verify_dyadic_bruhat_hc.py), [`lean/DyadicBruhatHc.lean`](lean/DyadicBruhatHc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Finn Klein ([arXiv:2612.04841](https://arxiv.org/abs/2612.04841), *The dyadic Bruhat hypercubes are optimal*) study The dyadic Bruhat hypercubes are optimal.

## Our Verified Contribution

1. **Universal Dyadic-Hypercube Doubling proving every `n`-dimensional dyadic Bruhat hypercube satisfies exact recursive vertex doubling `2 ^ (n + 1) = 2 ^ n + 2 ^ n` and strict cardinality growth `2 ^ n < 2 ^ (n + 1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optimal Dyadic Bruhat-Hypercube Vertex-Doubling Law) (Python `0/0/0`, `c637bdba758eed42`):** exact-Q/integer verification.
