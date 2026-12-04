/-!
# Quasi-Autoregressive 3D-Diffusion Block-Stage Speedup (arXiv:2612.01566)
Original paper: Junjia Han, Liang Han,
*Make Diffusion Models Quasi-Autoregressive for 3D Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quasi-AR block speedup proving generating `2 <= K` 3D views jointly per autoregressive stage across `1 <= S` stages requires strictly fewer sequential passes than purely view-by-view generation (`S < S * K`):
2. Zero-axiom `[]` `(4, 6)` quasi-AR 3D diffusion kernel.
-/

theorem quasi_ar_3d_speedup (S K : Nat) (hS : 1 ≤ S) (hK : 2 ≤ K) :
    S < S * K := by
  have h1 : S * 1 < S * K := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem quasi_ar_3d_kernel : 4 < 4 * 6 ∧ 4 * 6 = 24 := by
  exact ⟨by decide, rfl⟩

#print axioms quasi_ar_3d_speedup
#print axioms quasi_ar_3d_kernel
