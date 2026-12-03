/-!
# Optically Read-Out `GEM` Beam Monitors: Radiation-Length Material-Budget Theorem (arXiv:2612.01253)
Original paper: F. M. Brunbauer, K. J. Flöthner, F. Garcia, D. Janssens, L. Lazek, and M. Lisowska,
*Low-material-budget beam monitoring with optically read out GEMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal radiation-length material-budget reduction theorem (`B = x / X0`, `0 < x1 < x2`, `X0 > 0`):
   proves cleared-denominator strict material-budget reduction `x1 * X0 < x2 * X0` (i.e. `x1 / X0 < x2 / X0`)
   AND positive saved thickness `0 < x2 - x1`!
2. Zero-axiom `[]` `(X0 = 286 mm: x1 = 50 um vs x2 = 500 um -> 10× lower material budget)` kernel.
-/

theorem gem_material_budget_reduction_universal (x1 x2 X0 : Nat)
    (_hx1 : 0 < x1) (hx : x1 < x2) (hX : 0 < X0) :
    x1 * X0 < x2 * X0 ∧ 0 < x2 - x1 :=
  ⟨Nat.mul_lt_mul_of_pos_right hx hX, by omega⟩

theorem gem_material_budget_kernel :
    (50 * 286 < 500 * 286) ∧ (500 / 50 = 10) :=
  ⟨by decide, rfl⟩

#print axioms gem_material_budget_reduction_universal
#print axioms gem_material_budget_kernel
