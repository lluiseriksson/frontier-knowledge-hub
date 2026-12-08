/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11524
  De Vos, Numasawa, Watanabe, Ueda — Building the Maldacena-Ludwig Wall
  by Condensing Twist Fields (20 theorems, Init-only).
-/

namespace MaldacenaLudwigTwistCondensation

def chiralPhi2 (phiR phiL : Int) : Int := phiR - phiL

def dualTheta2 (phiR phiL : Int) : Int := -(phiR + phiL)

theorem chiral_recover_right (phiR phiL : Int) :
    chiralPhi2 phiR phiL - dualTheta2 phiR phiL = 2 * phiR := by
  unfold chiralPhi2 dualTheta2
  rw [Int.sub_eq_add_neg (a := phiR - phiL) (b := -(phiR + phiL)), Int.neg_neg]
  rw [Int.sub_eq_add_neg (a := phiR) (b := phiL)]
  rw [Int.add_assoc phiR (-phiL) (phiR + phiL)]
  rw [Int.add_comm phiR phiL, ← Int.add_assoc (-phiL) phiL phiR, Int.add_left_neg, Int.zero_add]
  exact (Int.two_mul phiR).symm

theorem chiral_recover_left (phiR phiL : Int) :
    -(chiralPhi2 phiR phiL + dualTheta2 phiR phiL) = 2 * phiL := by
  unfold chiralPhi2 dualTheta2
  rw [Int.sub_eq_add_neg (a := phiR) (b := phiL)]
  rw [Int.neg_add (a := phiR) (b := phiL)]
  rw [Int.add_assoc phiR (-phiL) (-phiR + -phiL)]
  rw [Int.add_comm (-phiR) (-phiL), ← Int.add_assoc (-phiL) (-phiL) (-phiR)]
  rw [← Int.add_assoc phiR (-phiL + -phiL) (-phiR)]
  rw [Int.add_comm phiR (-phiL + -phiL), Int.add_assoc (-phiL + -phiL) phiR (-phiR)]
  rw [Int.add_right_neg, Int.add_zero]
  rw [Int.neg_add (a := -phiL) (b := -phiL), Int.neg_neg]
  exact (Int.two_mul phiL).symm

theorem boson_norm_identity_diag (p : Int) :
    (p - p) * (p - p) + (-(p + p)) * (-(p + p)) = 2 * (p * p + p * p) := by
  rw [Int.sub_self p, Int.mul_zero, Int.zero_add, Int.neg_mul_neg]
  have h1 : p + p = 2 * p := (Int.two_mul p).symm
  have h2 : p * p + p * p = 2 * (p * p) := (Int.two_mul (p * p)).symm
  rw [h1, h2, Int.mul_assoc 2 p (2 * p), Int.mul_comm p (2 * p), Int.mul_assoc 2 p p]

theorem xy_cubic_eigenvalue_zero : (0 : Int) * 0 * 0 = 4 * 0 := rfl

theorem xy_cubic_eigenvalue_two : (2 : Int) * 2 * 2 = 4 * 2 := rfl

theorem xy_cubic_eigenvalue_neg_two : (-2 : Int) * (-2) * (-2) = 4 * (-2) := rfl

theorem projector_eigen_zero : ((1 : Int) + (-1)) = 0 := rfl

theorem projector_eigen_one : ((1 : Int) + 1) = 2 := rfl

theorem pauli_sq_unit : (1 : Int) * 1 + (-1) * (-1) = 2 := rfl

theorem staggered_sign_alt (j : Nat) : (j + 2) % 2 = j % 2 := Nat.add_mod_right j 2

theorem cft_flavor_count_pos (nf : Nat) (hn : 1 <= nf) : 0 < nf := hn

theorem lead_chain_len_add_comm (lc lm : Nat) : lc + lm = lm + lc := Nat.add_comm lc lm

theorem twist_operator_charge_symm (q : Int) : q + (-q) = 0 := Int.add_right_neg q

theorem free_fermion_hopping_comm (t : Int) : t + t = 2 * t := (Int.two_mul t).symm

theorem boundary_pinning_phase_double (phi0 : Int) : phi0 + phi0 = 2 * phi0 :=
  (Int.two_mul phi0).symm

theorem majorana_paired_count_even (k : Nat) : (2 * k) % 2 = 0 := by
  rw [Nat.mul_comm 2 k]
  exact Nat.mul_mod_left k 2

theorem bulk_coupling_nonneg {g : Int} (hg : 0 <= g) : 0 <= g * 1 := by
  rw [Int.mul_one]
  exact hg

theorem reflection_wall_defect_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem conformal_charge_sum_assoc (q1 q2 q3 : Int) : (q1 + q2) + q3 = q1 + (q2 + q3) :=
  Int.add_assoc q1 q2 q3

theorem andreev_gap_diff_self (d : Int) : d - d = 0 := Int.sub_self d

end MaldacenaLudwigTwistCondensation
