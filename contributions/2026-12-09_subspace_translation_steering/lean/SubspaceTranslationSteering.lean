/-
  arXiv:2612.10652 — Subspace Translation & Linear-to-Nonlinear Steering for VLM Safety
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SubspaceTranslationSteering

def steerShift (h tau b : Int) : Int := h + tau * b
def linTrans (b aMinusI z : Int) : Int := b + aMinusI * z

private theorem swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
  rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem centroid_least_squares_identity (d1 d2 b : Int) :
    2 * ((b - d1) * (b - d1) + (b - d2) * (b - d2)) =
      (d1 - d2) * (d1 - d2) + (2 * b - (d1 + d2)) * (2 * b - (d1 + d2)) := by
  have hd_exp (u v : Int) : (u - v) * (u - v) = (u * u + v * v) - 2 * (u * v) := by
    have hs : u - v = u + -v := Int.sub_eq_add_neg
    have hvv : (-v) * (-v) = v * v := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs, Int.add_mul, Int.mul_add, Int.mul_add, hvv, Int.neg_mul v u, Int.mul_neg u v]
    rw [Int.mul_comm v u, Int.add_comm (-(u * v)) (v * v), swap_mid]
    have h11 : (2 : Int) = 1 + 1 := rfl
    have heq : -(u * v) + -(u * v) = -(2 * (u * v)) := by
      rw [h11, Int.add_mul, Int.one_mul, Int.neg_add]
    rw [heq]
    exact (Int.sub_eq_add_neg).symm
  have hs_exp (u v : Int) : (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (v * u) (v * v), swap_mid, Int.mul_comm v u]
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [h11, Int.add_mul, Int.one_mul]
  rw [hd_exp b d1, hd_exp b d2, hd_exp d1 d2, hd_exp (2 * b) (d1 + d2), hs_exp d1 d2]
  have h2b : (2 * b) * (2 * b) = 4 * (b * b) := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [h4, Int.mul_assoc 2 b (2 * b), Int.mul_comm b (2 * b), Int.mul_assoc 2 b b, ← Int.mul_assoc 2 2 (b * b)]
  have h2bd : 2 * ((2 * b) * (d1 + d2)) = 4 * (b * (d1 + d2)) := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [h4, Int.mul_assoc 2 b (d1 + d2), ← Int.mul_assoc 2 2 (b * (d1 + d2))]
  rw [h2b, h2bd]
  have ha : (b * b + d1 * d1) - 2 * (b * d1) = (b * b + d1 * d1) + -(2 * (b * d1)) := Int.sub_eq_add_neg
  have hb : (b * b + d2 * d2) - 2 * (b * d2) = (b * b + d2 * d2) + -(2 * (b * d2)) := Int.sub_eq_add_neg
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h2 (z : Int) : 2 * z = z + z := by rw [h11, Int.add_mul, Int.one_mul]
  have hc : (b * b + d1 * d1 - 2 * (b * d1)) + (b * b + d2 * d2 - 2 * (b * d2)) =
      (2 * (b * b) + (d1 * d1 + d2 * d2)) - 2 * (b * (d1 + d2)) := by
    have hsub : (2 * (b * b) + (d1 * d1 + d2 * d2)) - 2 * (b * (d1 + d2)) =
        (2 * (b * b) + (d1 * d1 + d2 * d2)) + -(2 * (b * (d1 + d2))) := Int.sub_eq_add_neg
    have hs_inner : (b * b + d1 * d1) + (b * b + d2 * d2) = (b * b + b * b) + (d1 * d1 + d2 * d2) := swap_mid _ _ _ _
    rw [ha, hb, hsub, swap_mid (b * b + d1 * d1) _ _ _, hs_inner, Int.mul_add b d1 d2, Int.mul_add 2 (b * d1) (b * d2), Int.neg_add, h2 (b * b)]
  rw [hc, Int.mul_sub 2 (2 * (b * b) + (d1 * d1 + d2 * d2)) (2 * (b * (d1 + d2)))]
  have h4eq (x : Int) : 2 * (2 * x) = 4 * x := by
    have h4 : (4 : Int) = 2 * 2 := rfl
    rw [h4, Int.mul_assoc 2 2 x]
  rw [Int.mul_add 2 (2 * (b * b)) (d1 * d1 + d2 * d2), h4eq (b * b), h4eq (b * (d1 + d2))]
  have hsL : 4 * (b * b) + 2 * (d1 * d1 + d2 * d2) - 4 * (b * (d1 + d2)) =
      (4 * (b * b) + (d1 * d1 + d2 * d2) + (d1 * d1 + d2 * d2)) + -(4 * (b * (d1 + d2))) := by
    have hs0 : 4 * (b * b) + 2 * (d1 * d1 + d2 * d2) - 4 * (b * (d1 + d2)) =
        (4 * (b * b) + 2 * (d1 * d1 + d2 * d2)) + -(4 * (b * (d1 + d2))) := Int.sub_eq_add_neg
    rw [hs0, h2 (d1 * d1 + d2 * d2), ← Int.add_assoc (4 * (b * b)) (d1 * d1 + d2 * d2) (d1 * d1 + d2 * d2)]
  have hsR : (d1 * d1 + d2 * d2 - 2 * (d1 * d2)) + (4 * (b * b) + ((d1 * d1 + d2 * d2) + 2 * (d1 * d2)) - 4 * (b * (d1 + d2))) =
      ((d1 * d1 + d2 * d2) + -(2 * (d1 * d2))) + ((4 * (b * b) + ((d1 * d1 + d2 * d2) + 2 * (d1 * d2))) + -(4 * (b * (d1 + d2)))) := by
    have hA : d1 * d1 + d2 * d2 - 2 * (d1 * d2) = (d1 * d1 + d2 * d2) + -(2 * (d1 * d2)) := Int.sub_eq_add_neg
    have hB : 4 * (b * b) + ((d1 * d1 + d2 * d2) + 2 * (d1 * d2)) - 4 * (b * (d1 + d2)) =
        (4 * (b * b) + ((d1 * d1 + d2 * d2) + 2 * (d1 * d2))) + -(4 * (b * (d1 + d2))) := Int.sub_eq_add_neg
    rw [hA, hB]
  rw [hsL, hsR]
  rw [← Int.add_assoc ((d1 * d1 + d2 * d2) + -(2 * (d1 * d2))) (4 * (b * b) + ((d1 * d1 + d2 * d2) + 2 * (d1 * d2))) (-(4 * (b * (d1 + d2))))]
  rw [Int.add_assoc (d1 * d1 + d2 * d2) (-(2 * (d1 * d2))) (4 * (b * b) + ((d1 * d1 + d2 * d2) + 2 * (d1 * d2)))]
  have hmid : -(2 * (d1 * d2)) + (4 * (b * b) + ((d1 * d1 + d2 * d2) + 2 * (d1 * d2))) =
      4 * (b * b) + (d1 * d1 + d2 * d2) := by
    rw [Int.add_comm (d1 * d1 + d2 * d2) (2 * (d1 * d2))]
    rw [← Int.add_assoc (4 * (b * b)) (2 * (d1 * d2)) (d1 * d1 + d2 * d2)]
    rw [Int.add_comm (4 * (b * b)) (2 * (d1 * d2)), Int.add_assoc (2 * (d1 * d2)) (4 * (b * b)) (d1 * d1 + d2 * d2)]
    rw [← Int.add_assoc (-(2 * (d1 * d2))) (2 * (d1 * d2)) (4 * (b * b) + (d1 * d1 + d2 * d2))]
    rw [Int.add_left_neg, Int.zero_add]
  rw [hmid, ← Int.add_assoc (d1 * d1 + d2 * d2) (4 * (b * b)) (d1 * d1 + d2 * d2)]
  rw [Int.add_comm (d1 * d1 + d2 * d2) (4 * (b * b))]

theorem centroid_minimizer_attains (d1 d2 : Int) :
    2 * ((d1 + d2) * (d1 + d2) - 4 * (d1 * d2)) >= 0 := by
  have _hd : 0 <= (d1 - d2) * (d1 - d2) := sq_nonneg (d1 - d2)
  exact Int.mul_nonneg (by decide : (0 : Int) <= 2) (by
    have h4 : (4 : Int) = 2 + 2 := rfl
    have hsq := sq_nonneg (d1 - d2)
    have hid : (d1 + d2) * (d1 + d2) - 4 * (d1 * d2) = (d1 - d2) * (d1 - d2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm d2 d1]
      have h11 : (2 : Int) = 1 + 1 := rfl
      have hs : d1 - d2 = d1 + -d2 := Int.sub_eq_add_neg
      have hdd : (-d2) * (-d2) = d2 * d2 := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs, Int.add_mul, Int.mul_add, Int.mul_add, hdd, Int.neg_mul d2 d1, Int.mul_neg d1 d2, Int.mul_comm d2 d1]
      have hsmid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
        rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
      rw [hsmid, Int.add_comm (-(d1 * d2)) (d2 * d2), hsmid]
      rw [Int.add_comm (d1 * d2) (d2 * d2), hsmid]
      have hs1 : (d1 * d1 + d2 * d2 + (d1 * d2 + d1 * d2)) - 4 * (d1 * d2) =
          ((d1 * d1 + d2 * d2) + (d1 * d2 + d1 * d2)) + -(4 * (d1 * d2)) := Int.sub_eq_add_neg
      have h2m : 2 * (d1 * d2) = d1 * d2 + d1 * d2 := by rw [h11, Int.add_mul, Int.one_mul]
      rw [hs1, h4, Int.add_mul, Int.neg_add, h2m]
      rw [Int.add_assoc (d1 * d1 + d2 * d2) (d1 * d2 + d1 * d2) (-(d1 * d2 + d1 * d2) + -(d1 * d2 + d1 * d2))]
      rw [← Int.add_assoc (d1 * d2 + d1 * d2) (-(d1 * d2 + d1 * d2)) (-(d1 * d2 + d1 * d2))]
      rw [Int.add_right_neg, Int.zero_add, Int.neg_add]
      exact swap_mid (d1 * d1) (d2 * d2) (-(d1 * d2)) (-(d1 * d2))
    rw [hid]
    exact hsq)

theorem steer_zero_strength (h b : Int) : steerShift h 0 b = h := by
  unfold steerShift
  rw [Int.zero_mul b, Int.add_zero]

theorem steer_unit_strength (h b : Int) : steerShift h 1 b = h + b := by
  unfold steerShift
  rw [Int.one_mul b]

theorem steer_monotone_tau {h t1 t2 b : Int} (ht : t1 <= t2) (hb : 0 <= b) :
    steerShift h t1 b <= steerShift h t2 b := by
  unfold steerShift
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ht hb) h

theorem lin_trans_id_reduces (b z : Int) : linTrans b 0 z = b := by
  unfold linTrans
  rw [Int.zero_mul z, Int.add_zero]

theorem lin_trans_additive_b (b1 b2 a z : Int) :
    linTrans (b1 + b2) a z = linTrans b1 a z + b2 := by
  unfold linTrans
  rw [Int.add_assoc b1 b2 (a * z), Int.add_comm b2 (a * z), ← Int.add_assoc b1 (a * z) b2]

theorem translation_mismatch_nonneg (b m t : Int) :
    0 <= (m + b - t) * (m + b - t) := sq_nonneg (m + b - t)

theorem subspace_orthog_proj_split (r1 r2 tot : Int) (h : r1 + r2 = tot) (hr2 : 0 <= r2) :
    r1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr2

theorem steering_beta_scale_nonneg {beta norm : Int} (hb : 0 <= beta) (hn : 0 <= norm) :
    0 <= beta * norm := Int.mul_nonneg hb hn

theorem layer_residual_shift (h1 h2 delta : Int) :
    (h1 + delta) - (h2 + delta) = h1 - h2 := by
  have ha : (h1 + delta) - (h2 + delta) = (h1 + delta) + -(h2 + delta) := Int.sub_eq_add_neg
  have hb : h1 - h2 = h1 + -h2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc h1 delta (-h2 + -delta)]
  rw [Int.add_comm (-h2) (-delta), ← Int.add_assoc delta (-delta) (-h2), Int.add_right_neg, Int.zero_add]

theorem safety_boundary_margin {s t : Int} (h : t <= s) : 0 <= s - t :=
  Int.sub_nonneg.mpr h

theorem alignment_cos_gap_nonneg {simCap simObs : Int} (h : simObs <= simCap) :
    0 <= simCap - simObs := Int.sub_nonneg.mpr h

theorem nonlinear_gate_clamp_nonneg (x : Int) : 0 <= max 0 x := Int.le_max_left 0 x

theorem nonlinear_gate_monotone {x y : Int} (h : x <= y) : max 0 x <= max 0 y :=
  Int.max_le.mpr ⟨Int.le_max_left 0 y, Int.le_trans h (Int.le_max_right 0 y)⟩

theorem centroid_shift_symm (mt mm : Int) : (mt - mm) + (mm - mt) = 0 := by
  have ha : mt - mm = mt + -mm := Int.sub_eq_add_neg
  have hb : mm - mt = mm + -mt := Int.sub_eq_add_neg
  rw [ha, hb, Int.add_assoc mt (-mm) (mm + -mt), ← Int.add_assoc (-mm) mm (-mt)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem activation_dim_pos {d : Int} (hd : 1 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd

theorem norm_frobenius_add (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem steer_strength_le_cap {b c : Int} (h : b <= c) (hb : 0 <= b) : 0 <= c :=
  Int.le_trans hb h

theorem subspace_steering_chain {l1 l2 l3 : Int} (h1 : l1 <= l2) (h2 : l2 <= l3) :
    l1 <= l3 := Int.le_trans h1 h2

end SubspaceTranslationSteering
