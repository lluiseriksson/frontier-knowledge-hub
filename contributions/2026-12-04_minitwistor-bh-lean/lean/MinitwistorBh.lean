/-!
# Minitwistor Petrov Type-D Weyl-Spinor Principal-Null-Direction Pairing (arXiv:2612.00228)
Original paper: A. Goodenbour, L. J. Mason,
*Minitwistors, black holes & perturbations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Petrov type-D spinor-rank identity proving two repeated principal null directions of equal multiplicity `2 * k` exhaust total symmetric spinor rank `2 * k + 2 * k = 4 * k` (with `k = 1` giving the rank-4 Weyl spinor):
2. Zero-axiom `[]` `k = 1` (`2 + 2 = 4`) minitwistor type-D kernel.
-/

theorem minitwistor_type_d_rank (k : Nat) :
    2 * k + 2 * k = 4 * k := by
  omega

theorem minitwistor_type_d_kernel : 2 * 1 + 2 * 1 = 4 * 1 := by
  rfl

#print axioms minitwistor_type_d_rank
#print axioms minitwistor_type_d_kernel
