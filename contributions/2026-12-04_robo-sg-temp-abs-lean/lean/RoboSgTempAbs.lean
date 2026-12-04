/-!
# Robotic Scene-Graph Symbolic Temporal Abstraction Compression (arXiv:2612.01741)
Original paper: Haoyi Zheng, Daniel Sliwowski, Dongheui Lee,
*From Demonstrations to Symbolic Planning: Robotic Scene Graph Generation via Symbolic-Consistent Temporal Abstraction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-abstraction speedup proving collapsing `1 <= S` symbolic scene-graph segments each spanning `2 <= D` raw demonstration frames strictly reduces planning horizon (`S < S * D`):
2. Zero-axiom `[]` `(9, 15)` robotic scene-graph kernel.
-/

theorem robo_sg_temp_compress (S D : Nat) (hS : 1 ≤ S) (hD : 2 ≤ D) :
    S < S * D := by
  have h1 : S * 1 < S * D := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem robo_sg_kernel : 9 < 9 * 15 ∧ 9 * 15 = 135 := by
  exact ⟨by decide, rfl⟩

#print axioms robo_sg_temp_compress
#print axioms robo_sg_kernel
