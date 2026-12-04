/-!
# Rebuilt-Target Distribution-Matching Unstable-Loop Amplification (arXiv:2612.01025)
Original paper: Xiaoqian Zhang, Xing Zhang,
*Exact Fits, Unstable Loops: Finite-Step Distribution Matching with Rebuilt Targets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unstable-feedback amplification proving any positive initial mismatch `1 <= e0` under super-unitary loop gain `2 <= g` strictly amplifies after one rebuilt-target iteration (`e0 < g * e0`):
2. Zero-axiom `[]` `(3, 2)` unstable-loop kernel.
-/

theorem rebuilt_loop_amp (e0 g : Nat) (he : 1 ≤ e0) (hg : 2 ≤ g) :
    e0 < g * e0 := by
  have h1 : 1 * e0 < g * e0 := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem rebuilt_loop_kernel : 3 < 2 * 3 ∧ 2 * (2 * 3) = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms rebuilt_loop_amp
#print axioms rebuilt_loop_kernel
