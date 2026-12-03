# Critical Exponent of Simple Parry Infinite Words: Constructive Lean 4 Exact Confluent Parry Root Localization P(a) < 0 < P(a + 1) = a + 1 - b & Zero-Axiom [] Fibonacci Exponent Window

- **Original Paper:** Lubomira Dvorakova & Martina Moravcova, [arXiv:2612.03610](https://arxiv.org/abs/2612.03610)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c3b54b461200e3d3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_simple_parry_critical_exponent.py`](src/verify_simple_parry_critical_exponent.py), [`lean/SimpleParryCriticalExponent.lean`](lean/SimpleParryCriticalExponent.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lubomira Dvorakova and Martina Moravcova ([arXiv:2612.03610](https://arxiv.org/abs/2612.03610), *Critical exponent of infinite words coding `beta`-integers associated with simple Parry numbers*) introduce an algorithm via bispecial factors and return words for the critical and asymptotic critical exponents of simple Parry infinite words, prove their equality for every confluent simple Parry word, and determine repetition thresholds in the binary, ternary, and general confluent cases.

## Our Verified Contribution

1. **Exact All-`(m, a, b)` Confluent Simple Parry Root Localization & Zero-Axiom `[]` Fibonacci Critical-Exponent Window (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for EVERY degree `m >= 2` and EVERY `1 <= b <= a`: (a) exact telescoping polynomial identity `P_{m, a, b}(a + 1) = a + 1 - b >= 1 > 0`; (b) exact sign reversal `P_{m, a, b}(a) <= -b < 0`, localizing every confluent simple Parry base `beta` strictly inside `(a, a + 1)`; and (c) **ZERO-AXIOM `[]`** exact rational window `36/10 < 173/48 < 2 + phi` (`(2*173 - 5*48)^2 = 11236 < 11520 = 5*48^2`) for the Fibonacci simple Parry convergent `519/144`.
2. **120-Triple Confluent Parry Localization & Exact Word-Exponent Audit (Fibonacci, Pell, Tribonacci) (Python `0/0/0`):** Verifies `P(a) < 0 < P(a+1) = a+1-b` across 120 `(m, a, b)` triples, exact factor complexities `p(k) = k + 1` (Fibonacci, Pell) and `2k + 1` (Tribonacci), and exact rational maximal repetition exponents on prefixes of length 987, 1393, and 927.
