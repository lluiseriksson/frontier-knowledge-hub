# Bounded Gaps Between Primes H_1 <= 176: Constructive Lean 4 Universal Admissibility Shift-Invariance & Zero-Axiom [] Explicit 38-Tuple Diameter-176 Certificate

- **Original Paper:** Zhao Song & Song Yue, [arXiv:2612.03693](https://arxiv.org/abs/2612.03693)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c86c4995d90a5889`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bounded_prime_gaps_176.py`](src/verify_bounded_prime_gaps_176.py), [`lean/BoundedPrimeGaps176.lean`](lean/BoundedPrimeGaps176.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhao Song and Song Yue ([arXiv:2612.03693](https://arxiv.org/abs/2612.03693), *Bounded Gaps Between Primes: An Upper Bound of 176*) prove `H_1 = liminf (p_{n+1} - p_n) <= 176`, advancing the unconditional prime-gap record beyond Polymath8b (246), Stadlmann (240), SY26 (236), Axiom (212), OpenAI (186), and Sharifi (182).

## Our Verified Contribution

1. **Universal Admissibility Shift-Invariance & Zero-Axiom `[]` Admissible 38-Tuple Diameter-176 Certificate (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that shifting any tuple by any `s` preserves every omitted residue class modulo any `p > 0`, and kernel-certifies with **ZERO AXIOMS `[]`** an explicit strictly increasing `38`-tuple `H_38` of diameter EXACTLY `176` omitting at least one residue class mod EVERY prime `p <= 38`.
2. **Exhaustive Prime-Sieve Admissibility & 100-Shift Invariance Audit (Python `0/0/0`):** certifies `H_38` across all 12 primes `<= 38`, 100 integer shifts, and the full unconditional record progression `7e7 -> 4680 -> 600 -> 246 -> 240 -> 236 -> 212 -> 186 -> 182 -> 176`.
