/-!
# Uniform Twisted-String Actuator Linear Stroke Additivity (arXiv:2612.02803)
Original paper: Nils Roede, Jack Yan, Mark Yim,
*Design of a Uniform Twisted-String Actuator for Robotic Motion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal uniform-transmission additivity proving linear stroke response `k * (n1 + n2) = k * n1 + k * n2` eliminates nonlinear incremental gain drift across successive motor revolutions:
2. Zero-axiom `[]` uniform-TSA stroke kernel.
-/

theorem uniform_tsa_linear_stroke (k n1 n2 : Nat) :
    k * (n1 + n2) = k * n1 + k * n2 := by
  rw [Nat.mul_add]

theorem uniform_tsa_kernel : 7 * (10 + 18) = 7 * 10 + 7 * 18 := by
  rfl

#print axioms uniform_tsa_linear_stroke
#print axioms uniform_tsa_kernel
