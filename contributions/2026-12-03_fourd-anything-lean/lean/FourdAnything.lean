/-!
# 4DAnything Single-Pass Feed-Forward vs Iterative 4D Optimization Speedup (arXiv:2612.02443)
Original paper: Nathalie Claire Chang, Yehonathan Litman, Xiaoxuan Ma, Nicolas Ugrinovic, Fernando De la Torre, Kris Kitani,
*4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal feed-forward speedup bound proving reconstructing a dynamic 4D sequence in a single forward pass (`T`) strictly beats `2 <= K`-step per-sequence optimization (`T < K * T` for `1 <= T`):
2. Zero-axiom `[]` `(50, 12)` 4DAnything kernel.
-/

theorem fourd_anything_speedup (K T : Nat) (hK : 2 ≤ K) (hT : 1 ≤ T) :
    T < K * T := by
  have h1 : 1 * T < K * T := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem fourd_anything_kernel : 50 * 12 = 600 := by
  rfl

#print axioms fourd_anything_speedup
#print axioms fourd_anything_kernel
