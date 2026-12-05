# Integral Motivic Cohomology of Commutative C\*-Algebras (arXiv:2609.17621)

- **Author:** Ko Aoki (University of Copenhagen)
- **Core Results:**
  - **Motivic Refinement of Cortiñas--Thom (`Theorem main`):** For any compact Hausdorff space `X` (`C(X)` commutative unital complex `C^*`-algebra), proves Betti realization `H^i_mot(C(X); Z(j)) -> H^i_Bet(X; Z(j))` is bijective for all `i >= 2j >= 0` (covering the nonpositive `K`-theory range `2j - i <= 0` of `K_*(C(X)) ~= ku^{-*}(X)`) and surjective for `i = 2j - 1`.
  - **Rational & Mod-`p` Comparison (`Thms main-q, main-p`):** Establishes full equivalence mod `p` (`F_p(j)^mot(C(X)) ~= Gamma_Bet(X; F_p(j))` in `D(F_p)`) and rational bijectivity/surjectivity via the cd-topology going-down method, forcing the comparison fiber `F = fib(b_{j,X})` to be rational with vanishing `pi_{-i} F` for `i >= 2j`.
- **Verification:** `verify_motivic_cohom_commutative_cstar.py` + `MotivicCohomCommutativeCstar.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
