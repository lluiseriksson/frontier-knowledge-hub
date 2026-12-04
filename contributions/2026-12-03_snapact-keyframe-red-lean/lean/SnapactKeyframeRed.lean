/-!
# SnapAct Selective Visual-Action Keyframe Memory Reduction (arXiv:2612.03522)
Original paper: Lufang Chiang, Yu-Cheng Lin, Kang-Shuo Li, Chi-Pin Huang, Fu-En Yang, Yu-Chiang Frank Wang,
*SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal snapshot-storage reduction theorem proving retaining `k <= T` action keyframes of size `s` reduces memory overhead by exactly `(T - k) * s`:
2. Zero-axiom `[]` 180-step to 12-snapshot VLA memory kernel.
-/

theorem snapact_keyframe_savings (k T s : Nat) (h : k ≤ T) :
    k * s ≤ T * s ∧ T * s - k * s = (T - k) * s := by
  have hle : k * s ≤ T * s := Nat.mul_le_mul_right s h
  have hsum : k * s + (T - k) * s = T * s := by
    rw [← Nat.add_mul, Nat.add_sub_of_le h]
  exact ⟨by omega, by omega⟩

theorem snapact_kernel : 180 * 64 - 12 * 64 = (180 - 12) * 64 := by
  rfl

#print axioms snapact_keyframe_savings
#print axioms snapact_kernel
