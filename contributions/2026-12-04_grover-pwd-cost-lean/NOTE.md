# Fewer Guesses, Expensive Guesses: The Practical Impact of Grover's Algorithm on Password Cracking: Constructive Lean 4 Universal Grover Practical-Advantage Threshold proving for search space `N = s * s` (`1 <= s`), whenever quantum per-oracle cost `cQ` exceeds `s * cCl`, Grover total work `s * cQ` strictly exceeds classical brute force `(s * s) * cCl`

- **Original Paper:** Cillian Vickers-Hayes, Hannah McAleese, Hazel Murray, [arXiv:2612.06234](https://arxiv.org/abs/2612.06234)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c6690f275a010c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grover_pwd_cost.py`](src/verify_grover_pwd_cost.py), [`lean/GroverPwdCost.lean`](lean/GroverPwdCost.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cillian Vickers-Hayes, Hannah McAleese, Hazel Murray ([arXiv:2612.06234](https://arxiv.org/abs/2612.06234), *Fewer Guesses, Expensive Guesses: The Practical Impact of Grover's Algorithm on Password Cracking*) study Fewer Guesses, Expensive Guesses: The Practical Impact of Grover's Algorithm on Password Cracking.

## Our Verified Contribution

1. **Universal Grover Practical-Advantage Threshold proving for search space `N = s * s` (`1 <= s`), whenever quantum per-oracle cost `cQ` exceeds `s * cCl`, Grover total work `s * cQ` strictly exceeds classical brute force `(s * s) * cCl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Grover Password-Cracking Per-Guess Overhead Crossing Threshold) (Python `0/0/0`, `0c6690f275a010c7`):** exact-Q/integer verification.
