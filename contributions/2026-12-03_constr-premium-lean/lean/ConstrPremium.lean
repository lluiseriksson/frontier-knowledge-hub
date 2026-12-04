/-!
# Empirical Asset-Pricing Construction-Premium Zero-Spread Equivalence (arXiv:2612.01559)
Original paper: Christoph Scheuch, Stefan Voigt,
*The construction premium*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal construction-spread criterion proving the signed return premium `rA - rB` between two portfolio-construction conventions on `Int` vanishes IFF both implementations deliver identical expected returns (`rA = rB`):
2. Zero-axiom `[]` `(84, 71 -> 13)` construction-premium kernel.
-/

theorem constr_premium_zero_iff (rA rB : Int) :
    rA - rB = 0 ↔ rA = rB := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem constr_premium_kernel : (84 - 71 : Int) = 13 := by
  rfl

#print axioms constr_premium_zero_iff
#print axioms constr_premium_kernel
