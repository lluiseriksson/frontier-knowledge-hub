/-
Wave RU Item 4 — arXiv:2612.01739 [eess.IV]
Original paper: Niran Nataraj, Kenji Kawashima,
  "PhantomGate: A compute-matched test of when unlabeled video pays off in surgical instrument segmentation"
Our constructive formalization: exact compute-matched self-training ROI decomposition
separating true unlabeled payoff from phantom teacher-baseline inflation, plus exact
Dice >= IoU dominance inequality for binary segmentation masks.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem phantomgate_roi_decomposition (accStudent accTeacher accMatched : Int) :
    accStudent - accMatched = (accStudent - accTeacher) - (accMatched - accTeacher) := by
  omega

theorem phantomgate_false_positive_condition (accStudent accTeacher accMatched : Int)
    (hApparent : accTeacher < accStudent) (hPhantom : accStudent ≤ accMatched) :
    accStudent - accMatched ≤ 0 ∧ 0 < accStudent - accTeacher := by
  exact ⟨by omega, by omega⟩

theorem dice_ge_iou_exact (tp fp fn : Nat) :
    tp * (2 * tp + fp + fn) ≤ (2 * tp) * (tp + fp + fn) := by
  have hL : tp * (2 * tp + fp + fn) = 2 * (tp * tp) + tp * fp + tp * fn := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_left_comm tp 2 tp]
  have hR : (2 * tp) * (tp + fp + fn) = 2 * (tp * tp) + 2 * (tp * fp) + 2 * (tp * fn) := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_assoc]
  omega

#print axioms phantomgate_roi_decomposition
#print axioms phantomgate_false_positive_condition
#print axioms dice_ge_iou_exact

theorem phantomgate_roi_kernel : 80 * (2 * 80 + 10 + 15) ≤ (2 * 80) * (80 + 10 + 15) := by decide
#print axioms phantomgate_roi_kernel
