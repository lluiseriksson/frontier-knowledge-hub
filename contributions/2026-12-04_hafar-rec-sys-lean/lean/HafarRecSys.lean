/-!
# HAFAR Hallucination-Aware Filtering Recommender Precision Lift (arXiv:2612.05834)
Original paper: Faisal Baber, Dmitry I. Ignatov, Majid Sohrabi,
*HAFAR: Hallucination-Aware Filtering and Augmentation Refinement for LLM-Augmented Recommender Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hallucination-Pruning Precision Gain proving filtering `1 <= kDrop <= nHall` hallucinated items while retaining `1 <= nRel` relevant items strictly lifts recommendation precision in cross-multiplied exact form `nRel * (nRel + (nHall - kDrop)) < nRel * (nRel + nHall)`:
2. Zero-axiom `[]` `(12/20 < 12/15 -> 12*15 = 180 < 240 = 12*20)` HAFAR kernel.
-/

theorem hafar_rec_sys (nRel nHall kDrop : Nat)
    (hR : 1 ≤ nRel) (hPos : 1 ≤ kDrop) (hLe : kDrop ≤ nHall) :
    nRel * (nRel + (nHall - kDrop)) < nRel * (nRel + nHall) := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

theorem hafar_rec_sys_kernel : 12 * (12 + (8 - 5)) < 12 * (12 + 8) := by
  decide

#print axioms hafar_rec_sys
#print axioms hafar_rec_sys_kernel
