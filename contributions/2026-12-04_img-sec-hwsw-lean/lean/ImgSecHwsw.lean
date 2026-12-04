/-!
# Hardware-vs-Software AI-ML Image-Security Acceleration Latency Bound (arXiv:2612.05126)
Original paper: Poulomi Ghosh, Sudip Ghosh, Hafizur Rahaman,
*Hardware and Software Implementation of Image Security Algorithms With AI-ML Integration : A Comprehensive Survey*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hardware-Acceleration Batch Speedup proving per-frame FPGA/ASIC latency reduction `tHw + dSave = tSw` (`1 <= dSave`) across `nFrames >= 1` encrypted images strictly lowers total latency `nFrames * tHw < nFrames * tSw`:
2. Zero-axiom `[]` `(tHw = 4, dSave = 36, tSw = 40, nFrames = 100)` image-security kernel.
-/

theorem img_sec_hwsw (tHw dSave tSw nFrames : Nat)
    (hAcc : tHw + dSave = tSw) (hPos : 1 ≤ dSave) (hF : 1 ≤ nFrames) :
    tHw < tSw ∧ nFrames * tHw < nFrames * tSw := by
  have hLt : tHw < tSw := by omega
  have hMul : nFrames * tHw < nFrames * tSw := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem img_sec_kernel : 4 + 36 = 40 ∧ 100 * 4 < 100 * 40 := by
  exact ⟨rfl, by decide⟩

#print axioms img_sec_hwsw
#print axioms img_sec_kernel
