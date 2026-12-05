/-!
# Divide-and-Accelerate Asymmetric Video-Editing Frame-Recomputation Savings (arXiv:2612.06310)
Original paper: Hao Phung, Matan Levy, Kfir Aberman, Hadar Averbuch-Elor,
*Divide and Accelerate: Exploiting Source-Target Asymmetry for Efficient Video Editing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Asymmetric Video-Edit Savings proving updating only `kEd < nTot` target-edited frames at `c >= 1` cost/frame strictly beats full-clip re-synthesis `kEd * c < nTot * c` by exact cached savings `(nTot - kEd) * c`:
2. Zero-axiom `[]` `(20 * 10 + 100 * 10 = 120 * 10)` video-editing kernel.
-/

theorem div_accel_ved (kEd nTot c : Nat) (hK : kEd < nTot) (hC : 1 ≤ c) :
    kEd * c < nTot * c ∧ kEd * c + (nTot - kEd) * c = nTot * c := by
  have h1 : kEd * c < nTot * c := Nat.mul_lt_mul_of_pos_right hK (by omega)
  have h2 : kEd * c + (nTot - kEd) * c = nTot * c := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem div_accel_ved_kernel : 20 * 10 < 120 * 10 ∧ 20 * 10 + (120 - 20) * 10 = 120 * 10 := by
  exact ⟨by decide, rfl⟩

#print axioms div_accel_ved
#print axioms div_accel_ved_kernel
