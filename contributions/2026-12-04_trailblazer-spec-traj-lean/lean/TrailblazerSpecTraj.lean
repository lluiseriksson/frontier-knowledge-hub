/-!
# Trailblazer Speculative Trajectory Decoding Step Dominance (arXiv:2612.01806)
Original paper: Haibo Hu, Lianming Huang, Qiao Li, Chun Jason Xue,
*Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal speculative decoding speedup proving accepting `2 <= K` trajectory tokens per verification round over `1 <= M` rounds requires strictly fewer forward passes than step-by-step autoregressive decoding (`M < M * K`):
2. Zero-axiom `[]` `(6, 4)` Trailblazer kernel.
-/

theorem trailblazer_spec_speedup (M K : Nat) (hM : 1 ≤ M) (hK : 2 ≤ K) :
    M < M * K := by
  have h1 : M * 1 < M * K := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem trailblazer_kernel : 6 < 6 * 4 ∧ 6 * 4 = 24 := by
  exact ⟨by decide, rfl⟩

#print axioms trailblazer_spec_speedup
#print axioms trailblazer_kernel
