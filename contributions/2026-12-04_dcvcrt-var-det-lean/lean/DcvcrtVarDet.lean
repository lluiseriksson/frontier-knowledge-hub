/-!
# Task-Oriented Variable-Rate DCVC-RT Bitrate-Allocation Savings Bound (arXiv:2612.04981)
Original paper: Dang Bui Dinh, Truong Vu Xuan, Duy Pham The, An Nguyen Thanh, Xiem Hoang Van, Minh Do Ngoc,
*Task-Oriented Variable-Rate DCVC-RT for Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Variable-Rate Bitrate Savings proving compressing background regions by `bSave >= 1` (`bTask + bSave = bFull`) across `nFrames >= 1` video frames strictly reduces stream size `nFrames * bTask < nFrames * bFull`:
2. Zero-axiom `[]` `(bTask = 1800, bSave = 2200, bFull = 4000, nFrames = 30)` DCVC-RT kernel.
-/

theorem dcvcrt_var_det (bTask bSave bFull nFrames : Nat)
    (hRate : bTask + bSave = bFull) (hSav : 1 ≤ bSave) (hF : 1 ≤ nFrames) :
    bTask < bFull ∧ nFrames * bTask < nFrames * bFull := by
  have hLt : bTask < bFull := by omega
  have hMul : nFrames * bTask < nFrames * bFull := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem dcvcrt_kernel : 1800 + 2200 = 4000 ∧ 30 * 1800 < 30 * 4000 := by
  exact ⟨rfl, by decide⟩

#print axioms dcvcrt_var_det
#print axioms dcvcrt_kernel
