/-!
# CLOSURE-VLA Narrow Visual-State Token-Compression Speedup Bound (arXiv:2612.05230)
Original paper: Youwen Xu, Yunjie Tan, Rongxiang Zeng, Jing Guo, Zhijian Wu, Zhiyu Zhang, Yixian Li,
*CLOSURE-VLA: Narrow Visual States for Efficient Robot Policies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Narrow-State VLA Compression proving cropping `tDrop >= 1` background visual tokens (`tNar + tDrop = tFull`) strictly cuts per-step visual-attention cost `tNar * tNar < tFull * tFull`:
2. Zero-axiom `[]` `(tNar = 64, tDrop = 192, tFull = 256)` CLOSURE-VLA kernel.
-/

theorem closure_vla_vis (tNar tDrop tFull : Nat)
    (hPart : tNar + tDrop = tFull) (hDrop : 1 ≤ tDrop) :
    tNar < tFull ∧ tNar * tNar < tFull * tFull := by
  have hLt : tNar < tFull := by omega
  have h1 : tNar * tNar ≤ tNar * tFull := Nat.mul_le_mul_left tNar (by omega)
  have h2 : tNar * tFull < tFull * tFull := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt h1 h2⟩

theorem closure_vla_kernel : 64 + 192 = 256 ∧ 64 * 64 < 256 * 256 := by
  exact ⟨rfl, by decide⟩

#print axioms closure_vla_vis
#print axioms closure_vla_kernel
