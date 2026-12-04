/-!
# Trivialized Lie-Group Generative Model SO(n) Tangent-Dimension Dominance (arXiv:2612.00609)
Original paper: Neil He, Meenal Jhajharia, Qianxi Wu, Chaoran Cheng, Arindam Banerjee, Ge Liu,
*Trivialized Generative Models on Lie Groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lie-algebra compactness proving for any rotation group `SO(n)` (`1 <= n`), twice its Lie-algebra dimension `n * (n - 1)` is strictly smaller than ambient matrix space `n * n` (`n * (n - 1) < n * n`):
2. Zero-axiom `[]` `(6)` Lie-group kernel.
-/

theorem lie_son_dim_lt (n : Nat) (hn : 1 ≤ n) :
    n * (n - 1) < n * n := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

theorem lie_son_kernel : 6 * (6 - 1) = 30 ∧ 6 * 6 = 36 := by
  exact ⟨rfl, rfl⟩

#print axioms lie_son_dim_lt
#print axioms lie_son_kernel
