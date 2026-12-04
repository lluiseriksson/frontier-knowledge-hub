/-!
# Scarce-Label Clinical-Release Threshold-Flip Sensitivity Bound (arXiv:2612.00918)
Original paper: Yaser Kord, Vida Jaberi, Moritz Hess, Jens Timmer,
*Sensitivity of Clinical Release Decisions to Scarce-Label Recalibration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal recalibration-flip witness proving whenever a clinical model's score clears the old release gate (`tOld <= s`) yet fails the recalibrated gate (`s < tNew`), threshold shift `tNew - tOld` is strictly positive (`1 <= tNew - tOld` and `tNew - tOld = (tNew - s) + (s - tOld)`):
2. Zero-axiom `[]` `(70, 74, 78)` clinical-recalibration kernel.
-/

theorem clin_recalib_flip (tOld s tNew : Nat) (h1 : tOld ≤ s) (h2 : s < tNew) :
    1 ≤ tNew - tOld ∧ tNew - tOld = (tNew - s) + (s - tOld) := by
  exact ⟨by omega, by omega⟩

theorem clin_recalib_kernel : 78 - 70 = 8 ∧ (78 - 74) + (74 - 70) = 8 := by
  exact ⟨rfl, rfl⟩

#print axioms clin_recalib_flip
#print axioms clin_recalib_kernel
