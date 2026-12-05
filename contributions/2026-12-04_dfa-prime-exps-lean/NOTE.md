# DFA Primality is EXPSPACE-Complete: Constructive Lean 4 Universal Product-DFA Strict State Blowup proving intersecting two non-trivial DFAs (`2 <= q1`, `2 <= q2`) strictly exceeds both factor sizes `max q1 q2 < q1 * q2` and satisfies `4 <= q1 * q2`

- **Original Paper:** Annika Delb, Łukasz Orlikowski, Henry Sinclair-Banks, Daniel Alexander Spenner, Karol Węgrzycki, [arXiv:2612.06284](https://arxiv.org/abs/2612.06284)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bfc212bc2996a88b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dfa_prime_exps.py`](src/verify_dfa_prime_exps.py), [`lean/DfaPrimeExps.lean`](lean/DfaPrimeExps.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Annika Delb, Łukasz Orlikowski, Henry Sinclair-Banks, Daniel Alexander Spenner, Karol Węgrzycki ([arXiv:2612.06284](https://arxiv.org/abs/2612.06284), *DFA Primality is EXPSPACE-Complete*) study DFA Primality is EXPSPACE-Complete.

## Our Verified Contribution

1. **Universal Product-DFA Strict State Blowup proving intersecting two non-trivial DFAs (`2 <= q1`, `2 <= q2`) strictly exceeds both factor sizes `max q1 q2 < q1 * q2` and satisfies `4 <= q1 * q2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DFA Primality Non-Trivial Product-Automaton State-Growth Bound) (Python `0/0/0`, `bfc212bc2996a88b`):** exact-Q/integer verification.
