/-!
# On-Chip Frequency-Modulated Laser: Exact PDH Residual Amplitude Modulation Law (arXiv:2612.03190)
Original paper: Scott Bailey, Lothar Ratschbacher, Hannes Griesser, Sarah Scholten, Andre Luiten, et al.,
*On-chip frequency-modulated laser with suppressed residual amplitude modulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PDH sideband-asymmetry & zero-RAM lock-point equivalence theorem:
   for nonzero FM sideband amplitude `A != 0` and residual amplitude modulation `M`, proves:
   - `(A + M)^2 - (A - M)^2 = 4 * (A * M)` identically,
   - Zero heterodyne lock-point offset `(A + M)^2 = (A - M)^2` holds IF AND ONLY IF `M = 0`!
2. Zero-axiom `[]` `(A = 10, M = 0 -> offset 0; M = 1 -> offset 40 != 0)` kernel.
-/

theorem pdh_fm_ram_zero_offset_iff_universal (A M : Int) (hA : A ≠ 0) :
    (A + M) * (A + M) - (A - M) * (A - M) = 4 * (A * M) ∧
    ((A + M) * (A + M) = (A - M) * (A - M) ↔ M = 0) := by
  have hid : (A + M) * (A + M) - (A - M) * (A - M) = 4 * (A * M) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : M * A = A * M := Int.mul_comm M A
    rw [hc]; omega
  have hiff : (A + M) * (A + M) = (A - M) * (A - M) ↔ M = 0 := by
    refine ⟨?_, fun h => by rw [h, Int.add_zero, Int.sub_zero]⟩
    intro heq
    have hz : A * M = 0 := by omega
    match Int.decEq M 0 with
    | isTrue h => exact h
    | isFalse hne => exact absurd hz (Int.mul_ne_zero hA hne)
  exact ⟨hid, hiff⟩

theorem fm_laser_ram_kernel :
    (((10 + 0) * (10 + 0) - (10 - 0) * (10 - 0) : Int) = 0) ∧
    (((10 + 1) * (10 + 1) - (10 - 1) * (10 - 1) : Int) = 40) :=
  ⟨rfl, rfl⟩

#print axioms pdh_fm_ram_zero_offset_iff_universal
#print axioms fm_laser_ram_kernel
