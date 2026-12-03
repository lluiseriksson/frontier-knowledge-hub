# Sweep #581 — Congruence Families of X_{ns}^+(l): Constructive Lean 4 GL_2(F_l) Cartan-Normalizer Index Formulas, Brahmagupta-Fibonacci Norm & Galois-Involution Automorphism Law (`arXiv:2612.00111`)

- **Date (UTC):** 2026-12-03T02:44:33Z
- **Original author(s):** John Moon-Black ([arXiv:2612.00111](https://arxiv.org/abs/2612.00111))
- **Contribution:** `contributions/2026-12-03_nonsplit-cartan-xns-plus-indices-and-galois-normalizer-lean` (#565)
- **Verification:** Python `0/0/0` (`8d2be87cc9385b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Non-Split Cartan `N_{ns}(ℓ)` Index Formulas & Galois Normalizer Law (Lean 4 `2/2`, `0 Classical.choice`):** proves `[GL_2 : N_{ns}] = ℓ(ℓ-1)/2`, `[GL_2 : N_s] - [GL_2 : N_{ns}] = ℓ`, norm multiplicativity, and `J M(a,b) J = M(a,-b)` automorphism law.
  - **224-Check Odd-Prime `N_{ns}(ℓ)` Audit (`0/0/0`):** verifies 24 odd primes `ℓ=3..97` and 200 explicit `N_{ns}(ℓ)` Galois conjugations (`ℓ=3,5,7,11`).
