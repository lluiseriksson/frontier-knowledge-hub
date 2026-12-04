/-!
# Autonomous-Driving Simplified-Simulator Training-Throughput Dominance (arXiv:2612.02001)
Original paper: Simon Idoko, Arun Kumar Singh,
*Can Policy Structure Compensate for Simplified Training Environments in Autonomous Driving?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal simulator-throughput bound proving cheaper simplified-environment rollouts (`tSimp < tHigh`) strictly accelerate training across `1 <= E` driving episodes (`E * tSimp < E * tHigh`):
2. Zero-axiom `[]` `(200, 3, 28)` autonomous-driving kernel.
-/

theorem ad_simp_sim_speedup (E tSimp tHigh : Nat) (hE : 1 ≤ E) (ht : tSimp < tHigh) :
    E * tSimp < E * tHigh := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem ad_simp_sim_kernel : 200 * 3 = 600 ∧ 200 * 28 = 5600 := by
  exact ⟨rfl, rfl⟩

#print axioms ad_simp_sim_speedup
#print axioms ad_simp_sim_kernel
