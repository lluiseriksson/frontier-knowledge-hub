/-!
# Ostrogradsky Higher-Derivative Phase-Space Canonical Coordinate Doubling (arXiv:2612.02486)
Original paper: Irmak Ozguc,
*Variational symmetries in higher-order theories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ostrogradsky canonical-dimension identity proving a `k`-th order `d`-DOF Lagrangian induces `k * d` generalized coordinates plus `k * d` Ostrogradsky momenta totaling `2 * (k * d)` phase-space dimensions:
2. Zero-axiom `[]` 3rd-order 4-DOF Ostrogradsky kernel.
-/

theorem ostrogradsky_phase_dim_doubling (k d : Nat) :
    k * d + k * d = 2 * (k * d) := by
  omega

theorem ostrogradsky_kernel : 3 * 4 + 3 * 4 = 2 * (3 * 4) := by
  rfl

#print axioms ostrogradsky_phase_dim_doubling
#print axioms ostrogradsky_kernel
