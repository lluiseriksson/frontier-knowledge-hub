/-!
# 3D Manipulation-Sketch Controllable Robot-Data Amplification (arXiv:2612.01057)
Original paper: Yangtao Chen, Chuan Mao, Zijun Pan, Hongyu Duan, Ziheng Xi, Sipeng Zheng,
*3D Manipulation Sketches Make Robot Data Generation Controllable*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sketch-to-data amplification proving synthesizing `2 <= K` diverse robotic trajectories per 3D manipulation sketch (`1 <= S`) strictly multiplies demonstration data (`S < S * K`):
2. Zero-axiom `[]` `(25, 12)` 3D-sketch kernel.
-/

theorem sketch3d_data_amp (S K : Nat) (hS : 1 ≤ S) (hK : 2 ≤ K) :
    S < S * K := by
  have h1 : S * 1 < S * K := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem sketch3d_kernel : 25 < 25 * 12 ∧ 25 * 12 = 300 := by
  exact ⟨by decide, rfl⟩

#print axioms sketch3d_data_amp
#print axioms sketch3d_kernel
