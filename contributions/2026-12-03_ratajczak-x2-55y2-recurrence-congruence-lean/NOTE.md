# Ratajczak's Recurrence Congruence for Primes x^2 + 55y^2: Constructive Lean 4 Universal Brahmagupta Composition & Double Zero-Axiom [] O(log p) 51-Prime Kernel

- **Original Paper:** Junmin Yan, [arXiv:2612.03812](https://arxiv.org/abs/2612.03812)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a6b8d19809b46a0`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ratajczak_x2_55y2_recurrence.py`](src/verify_ratajczak_x2_55y2_recurrence.py), [`lean/RatajczakX255Y2Recurrence.lean`](lean/RatajczakX255Y2Recurrence.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junmin Yan ([arXiv:2612.03812](https://arxiv.org/abs/2612.03812), *A Proof of Ratajczak's Recurrence Congruence Conjecture for Primes of the Form `x^2 + 55y^2`*) proves Ratajczak's 2017 conjecture (OEIS A033235) that a prime `p` has the form `x^2 + 55y^2` iff `b(p) == 1 (mod p)` for `b(k) = -b(k-1) - b(k-2) + b(k-3) - b(k-4)` (`b(0..3) = 2,1,0,-1`).

## Our Verified Contribution

1. **Universal Brahmagupta Composition for `x^2 + 55y^2` & Double Zero-Axiom `[]` `O(log p)` Matrix-Exponentiation 51-Prime Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves the universal composition identity `(x1^2+55y1^2)(x2^2+55y2^2) = (x1x2-55y1y2)^2 + 55(x1y2+y1x2)^2`, certifies `disc(x^4+x^3+x^2-x+1) = 605 = 11*55` and first witnesses `(59, 71, 199, 229)`, and kernel-verifies with **ZERO AXIOMS `[]`** the exact equivalence `b(p) == 1 (mod p) <=> p = x^2 + 55y^2` across ALL 51 odd primes `p <= 240` via `O(log p)` `4x4` companion matrix exponentiation!
2. **Exhaustive 238-Odd-Prime (`p <= 1500`) Companion-Matrix Equivalence & Non-Principal Genus Separation Audit (Python `0/0/0`):** achieves 100% agreement (`238/238`) and verifies `b(p) != 1 (mod p)` on all primes with `(-55/p) = +1` represented by non-principal forms in the class group of `Q(sqrt(-55))`.
