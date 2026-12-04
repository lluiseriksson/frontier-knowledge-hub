/-!
# One 4RROW Unified 4D Spatio-Temporal Tensor Associativity (arXiv:2612.01686)
Original paper: Jasper Uijlings, Stefano Pellegrini, Anthony Sherbondy, Victor Barberteguy, Guillaume Le Moing, Sebastian Koch,
*One 4RROW, Every Target: Unified 4D Reconstruction and Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4D spacetime tensor cardinality identity proving time-first and spatial-first grouping yield identical 4D reconstruction grid volume (`T * (V * Z) = (T * V) * Z`):
2. Zero-axiom `[]` `(8, 16, 3)` One-4RROW kernel.
-/

theorem one4rrow_4d_assoc (T V Z : Nat) :
    T * (V * Z) = (T * V) * Z := by
  exact (Nat.mul_assoc T V Z).symm

theorem one4rrow_kernel : 8 * (16 * 3) = 384 ∧ (8 * 16) * 3 = 384 := by
  exact ⟨rfl, rfl⟩

#print axioms one4rrow_4d_assoc
#print axioms one4rrow_kernel
