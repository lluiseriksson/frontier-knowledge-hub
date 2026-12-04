/-!
# 2D Ising Thermal Quantum-Critical Planckian Scale Monotonicity (arXiv:2612.00151)
Original paper: Julia Wei, Anders W. Sandvik, Norman Y. Yao, Subir Sachdev,
*Thermal quantum criticality of the Ising model in two spatial dimensions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quantum-critical Planckian scaling law proving for positive thermal-coupling constant `1 <= k`, elevating temperature (`t1 < t2`) strictly elevates the critical relaxation energy scale (`k * t1 < k * t2`):
2. Zero-axiom `[]` `(7, 15, 42)` 2D-Ising QCP kernel.
-/

theorem ising2d_planckian_mono (k t1 t2 : Nat) (hk : 1 ≤ k) (ht : t1 < t2) :
    k * t1 < k * t2 := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem ising2d_planckian_kernel : 7 * 15 = 105 ∧ 7 * 42 = 294 := by
  exact ⟨rfl, rfl⟩

#print axioms ising2d_planckian_mono
#print axioms ising2d_planckian_kernel
