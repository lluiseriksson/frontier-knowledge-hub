# The Cuntz Semigroup & Order-Cancellation of Stable Rank One Rings (arXiv:2609.15670)

- **Authors:** Pere Ara, Francesc Perera, Guillem Quingles (Universitat Autònoma de Barcelona)
- **Core Results:**
  - **Cuntz Equivalence = Isomorphism in Stable Rank One (`Theorem A`, `Cor A`):** For any ring `R` with stable rank one and countably generated projective right `R`-modules `P, Q`, proves `P <~ Q` (Cuntz subequivalence) iff `P` is isomorphic to a pure submodule of `Q`, `P ~ Q` iff `P ~= Q`, and hence `V^*(R) -> CP(R)` is a monoid isomorphism.
  - **Order-Cancellation with Complements (`Thms B & C`):** Proves `P (+) T <~ Q (+) T => P <~ Q` for finitely generated projective `T`, and extends order-cancellation to countably generated submodules `D <= C <= R^n` admitting an algebraic complement `E` (`D (+) E <~ R^n <~ C (+) E`).
- **Verification:** `verify_cuntz_semigroup_stable_rank_one.py` + `CuntzSemigroupStableRankOne.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
