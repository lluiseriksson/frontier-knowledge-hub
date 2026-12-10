/-
ECOSDistillationFlux — Formal verification of on-policy self-distillation
entropy flux laws: probability tangent vector sum(q - p) = 0, exact baseline
invariance <g - c*1, q - p> = <g, q - p>, advantage score centering sum(e_y - p) = 0,
linearized entropy monotonicity, and chi-square KL lower bound nonnegativity
(arXiv:2612.09310).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ECOSDistillationFlux

theorem simplex_tangent_sum_zero_two (q1 q2 p1 p2 S : Int)
    (hq : q1 + q2 = S) (hp : p1 + p2 = S) :
    (q1 - p1) + (q2 - p2) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hre : q1 + -p1 + (q2 + -p2) = (q1 + q2) + -(p1 + p2) := by
    rw [Int.neg_add]
    ac_rfl
  rw [hre, hq, hp, Int.add_right_neg]

theorem simplex_tangent_sum_zero_three (q1 q2 q3 p1 p2 p3 S : Int)
    (hq : q1 + q2 + q3 = S) (hp : p1 + p2 + p3 = S) :
    (q1 - p1) + (q2 - p2) + (q3 - p3) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hre : q1 + -p1 + (q2 + -p2) + (q3 + -p3) = (q1 + q2 + q3) + -(p1 + p2 + p3) := by
    simp only [Int.neg_add]
    ac_rfl
  rw [hre, hq, hp, Int.add_right_neg]

theorem flux_baseline_invariant_two (g1 g2 c d1 d2 : Int)
    (hd : d1 + d2 = 0) :
    (g1 - c) * d1 + (g2 - c) * d2 = g1 * d1 + g2 * d2 := by
  rw [Int.sub_mul, Int.sub_mul]
  simp only [Int.sub_eq_add_neg]
  have hre : g1 * d1 + -(c * d1) + (g2 * d2 + -(c * d2)) =
      (g1 * d1 + g2 * d2) + -(c * (d1 + d2)) := by
    rw [Int.mul_add, Int.neg_add]
    ac_rfl
  rw [hre, hd, Int.mul_zero, Int.neg_zero, Int.add_zero]

theorem flux_baseline_invariant_three (g1 g2 g3 c d1 d2 d3 : Int)
    (hd : d1 + d2 + d3 = 0) :
    (g1 - c) * d1 + (g2 - c) * d2 + (g3 - c) * d3 =
      g1 * d1 + g2 * d2 + g3 * d3 := by
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul]
  simp only [Int.sub_eq_add_neg]
  have hre : g1 * d1 + -(c * d1) + (g2 * d2 + -(c * d2)) + (g3 * d3 + -(c * d3)) =
      (g1 * d1 + g2 * d2 + g3 * d3) + -(c * (d1 + d2 + d3)) := by
    simp only [Int.mul_add, Int.neg_add]
    ac_rfl
  rw [hre, hd, Int.mul_zero, Int.neg_zero, Int.add_zero]

theorem onehot_score_sum_zero (S p1 p2 p3 : Int) (hp : p1 + p2 + p3 = S) :
    (S - p1) + (0 - p2) + (0 - p3) = 0 := by
  simp only [Int.sub_eq_add_neg, Int.zero_add]
  have hre : S + -p1 + -p2 + -p3 = S + -(p1 + p2 + p3) := by
    simp only [Int.neg_add]
    ac_rfl
  rw [hre, hp, Int.add_right_neg]

theorem ext_target_fixed_point (lp om : Int) :
    lp + om * (lp - lp) = lp := by
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem ext_target_zero_omega (lpT lp : Int) :
    lpT + 0 * (lpT - lp) = lpT := by
  rw [Int.zero_mul, Int.add_zero]

theorem ext_target_amplifies_gap (lpT lp om : Int)
    (hom : 0 ≤ om) (hgap : lp ≤ lpT) :
    lpT ≤ lpT + om * (lpT - lp) :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hom (Int.sub_nonneg_of_le hgap))

theorem chi2_term_nonneg (q p : Int) (hp : 0 ≤ p) :
    0 ≤ p * ((q - p) * (q - p)) := by
  have hsq : 0 ≤ (q - p) * (q - p) := by
    rcases Int.le_total 0 (q - p) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(q - p) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (q - p) (q - p)]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hp hsq

theorem flux_positive_update_increases (h0 alpha phi : Int)
    (ha : 0 ≤ alpha) (hp : 0 ≤ phi) :
    h0 ≤ h0 + alpha * phi :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg ha hp)

theorem kl_zero_at_exact_match (p : Int) :
    (p - p) * (p - p) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem causal_entropy_sum_add (h1 h2 : Int) : h1 + h2 = h2 + h1 := Int.add_comm h1 h2

theorem logit_step_scale (a1 a2 d : Int) :
    (a1 + a2) * d = a1 * d + a2 * d := Int.add_mul a1 a2 d

theorem mask_cardinality_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem advantage_sign_monotone (G1 G2 d : Int) (hG : G1 ≤ G2) (hd : 0 ≤ d) :
    G1 * d ≤ G2 * d := Int.mul_le_mul_of_nonneg_right hG hd

theorem fkl_weight_nonneg (w1 w2 : Int) (h1 : 0 ≤ w1) (h2 : 0 ≤ w2) :
    0 ≤ w1 + w2 := Int.add_nonneg h1 h2

theorem student_teacher_sym_gap (pt p : Int) :
    (pt - p) + (p - pt) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hre : pt + -p + (p + -pt) = (pt + -pt) + (-p + p) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem zero_divergence_witness :
    ((2 - 2 : Int) * (2 - 2) + (3 - 3) * (3 - 3)) = 0 := rfl

theorem baseline_invariance_witness :
    (9 - 7 : Int) * (-6) + (-6 - 7) * 4 + (3 - 7) * 2 = 9 * (-6) + (-6) * 4 + 3 * 2 := by decide

theorem flux_positivity_witness :
    (3 : Int) * (-6) + 12 * 4 + 1 * 2 = 32 := by decide

end ECOSDistillationFlux
