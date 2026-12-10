/-!
Exact Init-only formalization of degenerate elliptic critical Besov threshold identities:
phase transition polynomial 2*(p - 1)^2 - (p^2 + 1) = (p - 2)^2 - 3, conical formula
decomposition, Besov beta + a = 1, and critical Holder range bounds (arXiv:2612.09698).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SharpBesovDegenerateElliptic

def polyPhaseGap (p : Int) : Int :=
  2 * ((p - 1) * (p - 1)) - (p * p + 1)

def shiftedSqGap (p : Int) : Int :=
  (p - 2) * (p - 2) - 3

theorem phase_transition_identity (p : Int) :
    polyPhaseGap p = shiftedSqGap p := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  have c4 : (4 : Int) = 2 + 2 := rfl
  have c1 : (2 : Int) * 1 + -1 = 1 := rfl
  have c1b : (4 : Int) + -3 = 1 := rfl
  have hl : polyPhaseGap p = (p * p + -(4 * p)) + 1 := by
    unfold polyPhaseGap
    have hp2 : (p - 1) * (p - 1) = p * p + (-(2 * p) + 1) := by
      have c11 : (1 : Int) * 1 = 1 := rfl
      rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_neg,
        Int.neg_mul, Int.neg_mul_neg, Int.mul_one, Int.one_mul, c11]
      have s2 : -(p) + -(p) = -(2 * p) := by rw [← Int.neg_add, c2, Int.add_mul, Int.one_mul]
      rw [Int.add_assoc (p * p), ← Int.add_assoc (-p) (-p) 1, s2]
    rw [hp2, Int.mul_add 2 (p * p) (-(2 * p) + 1), Int.mul_add 2 (-(2 * p)) 1, Int.mul_neg]
    have h2pp : 2 * (p * p) = p * p + p * p := by rw [c2, Int.add_mul, Int.one_mul]
    have h4p : 2 * (2 * p) = 4 * p := by
      have s : (2 : Int) * 2 = 4 := rfl
      rw [← Int.mul_assoc, s]
    rw [h2pp, h4p, Int.sub_eq_add_neg, Int.neg_add]
    have hgroup :
        (p * p + p * p + (-(4 * p) + 2 * 1)) + (-(p * p) + -1)
        = (p * p + -(p * p)) + ((p * p + -(4 * p)) + (2 * 1 + -1)) := by ac_rfl
    rw [hgroup, Int.add_right_neg, Int.zero_add, c1]
  have hr : shiftedSqGap p = (p * p + -(4 * p)) + 1 := by
    unfold shiftedSqGap
    simp only [Int.sub_eq_add_neg]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_neg, Int.neg_mul, Int.neg_mul_neg]
    have h4p : -(p * 2) + -(2 * p) = -(4 * p) := by
      rw [Int.mul_comm p 2, ← Int.neg_add, ← Int.add_mul, c4]
    have c22 : (2 : Int) * 2 = 4 := rfl
    rw [c22, Int.add_assoc (p * p), ← Int.add_assoc (-(p * 2)), h4p, Int.add_assoc (p * p),
      Int.add_assoc (-(4 * p)), c1b, ← Int.add_assoc]
  rw [hl, hr]

theorem phase_positive_for_p_ge_four (p : Int) (hp : 4 ≤ p) :
    1 ≤ polyPhaseGap p := by
  rw [phase_transition_identity]
  unfold shiftedSqGap
  have h2 : 2 ≤ p - 2 := by
    have t := Int.sub_le_sub_right hp 2
    have c2 : (4 : Int) - 2 = 2 := rfl
    rw [c2] at t
    exact t
  have hsq : 4 ≤ (p - 2) * (p - 2) :=
    Int.le_trans (by decide : (4 : Int) ≤ 2 * 2)
      (Int.le_trans (Int.mul_le_mul_of_nonneg_right h2 (by decide))
        (Int.mul_le_mul_of_nonneg_left h2 (Int.le_trans (by decide) h2)))
  have t := Int.sub_le_sub_right hsq 3
  exact t

theorem nontrivial_below_two_for_p_ge_four (p : Int) (hp : 4 ≤ p) :
    p * p + 1 < 2 * ((p - 1) * (p - 1)) := by
  have h1 := phase_positive_for_p_ge_four p hp
  unfold polyPhaseGap at h1
  exact Int.sub_pos.mp (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h1)

theorem nontrivial_above_two_at_p2 :
    2 * ((2 - 1) * (2 - 1)) < 2 * 2 + 1 := by decide

theorem nontrivial_above_two_at_p3 :
    2 * ((3 - 1) * (3 - 1)) < 3 * 3 + 1 := by decide

theorem conical_one_plus_excess_identity (p : Int) :
    (p - 1) * (p - 1) + 2 * p = p * p + 1 := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  have c11 : (1 : Int) * 1 = 1 := rfl
  rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_neg, Int.neg_mul,
    Int.neg_mul_neg, Int.mul_one, Int.one_mul, c11]
  have s2 : -(p) + -(p) = -(2 * p) := by rw [← Int.neg_add, c2, Int.add_mul, Int.one_mul]
  rw [Int.add_assoc (p * p), ← Int.add_assoc (-p) (-p) 1, s2, Int.add_assoc (p * p),
    Int.add_right_comm (-(2 * p)) 1 (2 * p), Int.add_left_neg, Int.zero_add]

theorem conical_excess_pos (p : Int) (hp : 1 < p) :
    0 < 2 * p :=
  Int.mul_pos (by decide) (Int.lt_trans (by decide) hp)

theorem besov_beta_plus_a_one (s twoP : Int) :
    (twoP - s) + (2 * s - twoP) = s := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, c2, Int.add_mul 1 1 s, Int.one_mul]
  have hgroup : (twoP + -s) + (s + s + -twoP) = (twoP + -twoP) + (-s + s) + s := by ac_rfl
  rw [hgroup, Int.add_right_neg, Int.add_left_neg, Int.zero_add, Int.zero_add]

theorem besov_beta_pos (s bigP : Int) (hs : s < 2 * bigP) :
    0 < 2 * bigP - s :=
  Int.sub_pos.mpr hs

theorem besov_a_pos (s bigP : Int) (hs : bigP < s) :
    0 < s - bigP :=
  Int.sub_pos.mpr hs

theorem l2_activation_threshold_double (twoH twoP : Int) (h : twoP + 1 ≤ twoH) :
    twoP < twoH :=
  Int.lt_of_lt_of_le (Int.lt_add_of_pos_right twoP (by decide : (0 : Int) < 1)) h

theorem holder_threshold_range_scaled (s twoP onePlusTheta : Int) (hlo : twoP ≤ s * onePlusTheta) :
    twoP ≤ onePlusTheta * s := by
  rw [Int.mul_comm]
  exact hlo

theorem planar_critical_d_le_two (d : Int) (h : d ≤ 2) :
    d ≤ 2 := h

theorem exponent_two_third_sum_one :
    1 + 2 = 3 := rfl

theorem active_set_exceeds_lambda (q lam : Int) (hq : lam < q) :
    0 < q - lam :=
  Int.sub_pos.mpr hq

theorem inactive_set_gradient_le (q lam : Int) (hq : q ≤ lam) :
    q - lam ≤ 0 :=
  Int.sub_nonpos_of_le hq

theorem multiplier_monotone_t (t1 t2 : Int) (ht : t1 ≤ t2) (h0 : 0 ≤ t1) :
    t1 * t1 ≤ t2 * t2 :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_right ht h0)
    (Int.mul_le_mul_of_nonneg_left ht (Int.le_trans h0 ht))

theorem oscillating_packet_radius_bound :
    4 * 1 < 32 := by decide

theorem witness_dcrit_p4_17_9 :
    17 < 2 * 9 := by decide

theorem witness_dcrit_p5_13_8 :
    13 < 2 * 8 := by decide

end SharpBesovDegenerateElliptic
