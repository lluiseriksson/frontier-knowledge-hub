/-!
# Charged Proca-Field Constant-Magnetic-Field Uniform Landau-Level Spacing (arXiv:2612.01777)
Original paper: Emerson B. S. Corrêa, Manuel E. M. Cancino, Angel Sánchez,
*Exact Green's Function of a Charged Proca Field in a Constant Magnetic Background*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Landau-ladder spacing identity proving incrementing Landau quantum number `n -> n + 1` shifts `(2 * n + 1) * eB` by exact cyclotron quantum `2 * eB` (`(2 * (n + 1) + 1) * eB = (2 * n + 1) * eB + 2 * eB`):
2. Zero-axiom `[]` `(n=5, eB=13 -> 143 -> 169)` Proca-Landau kernel.
-/

theorem proca_landau_step (n eB : Nat) :
    (2 * (n + 1) + 1) * eB = (2 * n + 1) * eB + 2 * eB := by
  have h1 : 2 * (n + 1) + 1 = (2 * n + 1) + 2 := by omega
  rw [h1, Nat.add_mul]

theorem proca_landau_kernel : (2 * (5 + 1) + 1) * 13 = (2 * 5 + 1) * 13 + 2 * 13 := by
  rfl

#print axioms proca_landau_step
#print axioms proca_landau_kernel
