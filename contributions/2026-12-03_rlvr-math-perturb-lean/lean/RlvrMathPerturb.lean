/-!
# RLVR MATH-Perturb Old-Answer Contamination Paradox (arXiv:2612.03956)
Original paper: Mao Li,
*RLVR Makes Old Answers More Common on MATH-Perturb but Not on New Problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal error-share concentration theorem proving total error reduction (`eOld1 + eNew1 < eOld0 + eNew0`) with non-decreasing old-answer count (`eOld0 <= eOld1`) strictly increases old-answer error share:
2. Zero-axiom `[]` MATH-Perturb contamination kernel.
-/

theorem rlvr_old_answer_share_rises (eOld0 eNew0 eOld1 eNew1 : Nat)
    (hpos : 0 < eOld0) (hold : eOld0 ≤ eOld1) (htot : eOld1 + eNew1 < eOld0 + eNew0) :
    eOld0 * (eOld1 + eNew1) < eOld1 * (eOld0 + eNew0) := by
  have h1 : eOld0 * (eOld1 + eNew1) < eOld0 * (eOld0 + eNew0) :=
    Nat.mul_lt_mul_of_pos_left htot hpos
  have h2 : eOld0 * (eOld0 + eNew0) ≤ eOld1 * (eOld0 + eNew0) :=
    Nat.mul_le_mul_right (eOld0 + eNew0) hold
  omega

theorem rlvr_perturb_kernel : 6 * (7 + 5) < 7 * (6 + 14) := by
  decide

#print axioms rlvr_old_answer_share_rises
#print axioms rlvr_perturb_kernel
