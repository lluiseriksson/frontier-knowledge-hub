# S-Equivalent Seifert Forms With No Common Knot: Mod-64 Bijection Uniqueness, Alexander Identity & Complete GL_2(Z) Non-Congruence Proofs in Lean 4

- **Original Paper:** Wenbiao Liu & Han Yuan, [arXiv:2612.01615](https://arxiv.org/abs/2612.01615)
- **Date (UTC):** 2026-12-02T23:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`35ddfb2004819dea`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_seifert_livingston.py`](src/verify_seifert_livingston.py), [`lean/SeifertLivingston.lean`](lean/SeifertLivingston.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenbiao Liu and Han Yuan ([arXiv:2612.01615](https://arxiv.org/abs/2612.01615), *S-Equivalent Seifert Forms with No Common Knot*) answer Livingston's surjectivity question in the negative: Theorem `thm:explicit` exhibits the discriminant `-151` pair `V_0 = [[1,1],[0,38]]`, `V_1 = [[2,1],[0,19]]`, and Theorem `thm:family` builds an infinite family `V = [[1,1],[0,m]]`, `V' = [[64, u+1],[u, c]]` for primes `q > 512`, `m = 2q`, `64*c = u^2 + u + m` with common Alexander polynomial `m*(t-1)^2 + t`.

## Our Verified Contribution

1. **Constructive Mod-64 Even-Bijection & Uniqueness Proof (Lean 4):** Proves constructively for ALL even `u_1 = 2*k_1, u_2 = 2*k_2` (`0 <= k_1, k_2 < 32`) that `u_1^2 + u_1 === u_2^2 + u_2 (mod 64)` forces `k_1 = k_2` (via odd-factor cancellation mod `2^5`), and certifies the complete 32-element bijection mod 64 with zero axioms — establishing existence & uniqueness of `u` for EVERY even `m`.
2. **Exact Alexander Polynomial, Discriminant & Universal `GL_2(Z)` Non-Congruence Proofs (Lean 4):** Proves `det(t*V' - V'^T) = m*(t-1)^2 + t` and `det(V' + V'^T) = 4m - 1` identically over `Int`, AND proves BOTH `Q_{V_1}(x, y) != 1` (`8*Q_{V_1} = (4x+y)^2 + 151*y^2`) AND `Q_{V'}(x, y) != 1` for ALL `m >= 65` (`256*Q_{V'} = (128x + (2u+1)y)^2 + (4m-1)*y^2`), proving non-congruence unconditionally.
3. **25-Prime Family & Exhaustive Lattice Audit (Python `0/0/0`):** Audits `V_0, V_1` on `[-50, 50]^2`, verifies the 32-element bijection mod 64, and verifies all first `25` primes `q > 512` (`q = 521..673`).
