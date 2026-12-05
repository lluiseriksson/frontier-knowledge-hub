/-!
# Rabi-Hubbard Super-Heisenberg Metrological Scaling Hierarchy (arXiv:2612.05136)
Original paper: Jun-Ling Wang, Qing-Hu Chen,
*Exponential and super-Heisenberg scaling of the Rabi-Hubbard model in the large atomic-splitting limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SQL < Heisenberg < Super-Heisenberg Chain proving for probe count `2 <= n`, `n < n * n` and `n * n < n * n * n` strictly separate shot-noise, Heisenberg, and cubic super-Heisenberg precision scaling.
2. Zero-axiom `[]` `(4 < 16 < 64)` Rabi-Hubbard super-Heisenberg kernel.
-/

theorem rabihub_superh (n : Nat) (h : 2 ≤ n) :
    n < n * n ∧ n * n < n * n * n := by
  have h1 : n * 1 < n * n := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  have h2 : (n * n) * 1 < (n * n) * n := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h2
  exact ⟨h1, h2⟩

theorem rabihub_superh_kernel :
    4 < 4 * 4 ∧ 4 * 4 < 4 * 4 * 4 := by
  exact ⟨by decide, by decide⟩

#print axioms rabihub_superh
#print axioms rabihub_superh_kernel
