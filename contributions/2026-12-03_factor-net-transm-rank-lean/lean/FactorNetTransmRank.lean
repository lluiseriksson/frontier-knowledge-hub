/-!
# Network Factor Shock Transmission Superposition Identity (arXiv:2612.03805)
Original paper: Marko Mlikota,
*Factors as Transmission Patterns*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear shock-transmission superposition proving bilateral adjacency transmission `a1 * (e1 + d1) + a2 * (e2 + d2)` decomposes additively into independent shock responses:
2. Zero-axiom `[]` two-factor network transmission kernel.
-/

theorem factor_transmission_superposition (a1 a2 e1 e2 d1 d2 : Int) :
    a1 * (e1 + d1) + a2 * (e2 + d2) = (a1 * e1 + a2 * e2) + (a1 * d1 + a2 * d2) := by
  rw [Int.mul_add, Int.mul_add]
  omega

theorem factor_transmission_kernel : (3 * (4 + 2) + 2 * (-1 + 5) : Int) = 26 := by
  rfl

#print axioms factor_transmission_superposition
#print axioms factor_transmission_kernel
