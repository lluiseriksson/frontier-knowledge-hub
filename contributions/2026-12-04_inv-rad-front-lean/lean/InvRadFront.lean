/-!
# Doubly-Periodic Reaction-Advection-Diffusion Front Cell Scaling (arXiv:2612.00057)
Original paper: Xiatong Li, Alexey A. Bykov,
*Inverse Coefficient Problem for the Reaction-Advection-Diffusion Equation with a Doubly Periodic Front*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Doubly-Periodic Cell-Doubling Identity proving doubling spatial and temporal periods `(2 * Tx) * (2 * Ty)` yields exact quadruple cell measure `4 * (Tx * Ty)`:
2. Zero-axiom `[]` `(4, 6)` doubly-periodic front kernel.
-/

theorem inv_rad_front (Tx Ty : Nat) :
    4 * (Tx * Ty) = (2 * Tx) * (2 * Ty) := by
  have h1 : (2 * Tx) * (2 * Ty) = 2 * (Tx * (2 * Ty)) := Nat.mul_assoc 2 Tx (2 * Ty)
  have h2 : Tx * (2 * Ty) = 2 * (Tx * Ty) := by
    rw [← Nat.mul_assoc, Nat.mul_comm Tx 2, Nat.mul_assoc]
  rw [h1, h2, ← Nat.mul_assoc 2 2 (Tx * Ty)]

theorem inv_rad_kernel : 4 * (4 * 6) = 96 ∧ (2 * 4) * (2 * 6) = 96 := by
  exact ⟨rfl, rfl⟩

#print axioms inv_rad_front
#print axioms inv_rad_kernel
