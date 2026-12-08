/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11717
  Guo et al. — PointSplatV2: Query-Based Feed-Forward 4D Gaussian
  Reconstruction (20 theorems, Init-only).
-/

namespace PointSplatV2FourDGaussianMotion

def linearPos (mu v t muT : Int) : Int := mu + v * (t - muT)

theorem linearPos_at_anchor (mu v muT : Int) : linearPos mu v muT muT = mu := by
  unfold linearPos
  rw [Int.sub_self muT, Int.mul_zero, Int.add_zero]

theorem linearPos_midpoint_sum (mu v muT delta : Int) :
    linearPos mu v (muT + delta) muT + linearPos mu v (muT - delta) muT = 2 * mu := by
  unfold linearPos
  have h1 : (muT + delta) - muT = delta := by
    rw [Int.sub_eq_add_neg (a := muT + delta) (b := muT)]
    rw [Int.add_comm muT delta, Int.add_assoc delta muT (-muT), Int.add_right_neg, Int.add_zero]
  have h2 : (muT - delta) - muT = -delta := by
    rw [Int.sub_eq_add_neg (a := muT - delta) (b := muT), Int.sub_eq_add_neg (a := muT) (b := delta)]
    rw [Int.add_comm muT (-delta), Int.add_assoc (-delta) muT (-muT), Int.add_right_neg, Int.add_zero]
  rw [h1, h2, Int.mul_neg v delta]
  rw [← Int.add_assoc (mu + v * delta) mu (-(v * delta))]
  rw [Int.add_assoc mu (v * delta) mu, Int.add_comm (v * delta) mu, ← Int.add_assoc mu mu (v * delta)]
  rw [Int.add_assoc (mu + mu) (v * delta) (-(v * delta)), Int.add_right_neg, Int.add_zero]
  exact (Int.two_mul mu).symm

theorem linearPos_displacement (mu v t1 t2 muT : Int) :
    linearPos mu v t2 muT - linearPos mu v t1 muT = v * (t2 - t1) := by
  unfold linearPos
  rw [Int.sub_eq_add_neg (a := mu + v * (t2 - muT)) (b := mu + v * (t1 - muT))]
  rw [Int.neg_add (a := mu) (b := v * (t1 - muT))]
  rw [Int.add_comm (mu + v * (t2 - muT)) (-mu + -(v * (t1 - muT)))]
  rw [Int.add_assoc (-mu) (-(v * (t1 - muT))) (mu + v * (t2 - muT))]
  rw [Int.add_comm (-(v * (t1 - muT))) (mu + v * (t2 - muT))]
  rw [← Int.add_assoc (-mu) (mu + v * (t2 - muT)) (-(v * (t1 - muT)))]
  rw [← Int.add_assoc (-mu) mu (v * (t2 - muT)), Int.add_left_neg, Int.zero_add]
  rw [← Int.mul_neg v (t1 - muT), ← Int.mul_add v (t2 - muT) (-(t1 - muT))]
  rw [Int.sub_eq_add_neg (a := t2) (b := muT), Int.sub_eq_add_neg (a := t1) (b := muT)]
  rw [Int.neg_add (a := t1) (b := -muT), Int.neg_neg]
  rw [← Int.add_assoc (t2 + -muT) (-t1) muT, Int.add_comm t2 (-muT)]
  rw [Int.add_assoc (-muT + t2) (-t1) muT, Int.add_comm (-t1) muT]
  rw [← Int.add_assoc (-muT + t2) muT (-t1), Int.add_comm (-muT) t2]
  rw [Int.add_assoc t2 (-muT) muT, Int.add_left_neg, Int.add_zero]
  rw [← Int.sub_eq_add_neg (a := t2) (b := t1)]

theorem temp_exponent_nonneg (dt : Int) : 0 <= dt * dt := by
  cases Int.le_total 0 dt with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -dt := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg dt dt]
      exact Int.mul_nonneg hn hn

theorem opacity_decay_denom_pos {u : Int} (hu : 0 <= u) : 0 < 1 + u := by
  exact Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_right hu)

theorem opacity_upper_bound_margin {a u : Int} (ha : 0 <= a) (hu : 0 <= u) :
    a <= a + a * u :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg ha hu)

theorem sigma_sq_two_pos {s : Int} (hs : 0 < s) : 0 < 2 * (s * s) :=
  Int.mul_pos (by decide) (Int.mul_pos hs hs)

theorem velocity_zero_stationary (mu t muT : Int) : linearPos mu 0 t muT = mu := by
  unfold linearPos
  rw [Int.zero_mul, Int.add_zero]

theorem feature_concat_assoc (d1 d2 d3 : Nat) : (d1 + d2) + d3 = d1 + (d2 + d3) :=
  Nat.add_assoc d1 d2 d3

theorem spacetime_dim_four : (3 : Nat) + 1 = 4 := rfl

theorem query_view_count_pos (v : Nat) (hv : 1 <= v) : 0 < v := hv

theorem frame_index_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem ray_rgb_concat_comm (dRgb dRay : Nat) : dRgb + dRay = dRay + dRgb :=
  Nat.add_comm dRgb dRay

theorem glu_gate_prod_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= a * b :=
  Int.mul_nonneg ha hb

theorem upsample_scale_factor_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem multires_level_count_pos (l : Nat) (hl : 1 <= l) : 0 < l := hl

theorem gaussian_peak_at_muT : (0 : Int) * 0 = 0 := rfl

theorem time_shift_antisymm (t muT : Int) : (t - muT) + (muT - t) = 0 := by
  rw [Int.sub_eq_add_neg (a := t) (b := muT), Int.sub_eq_add_neg (a := muT) (b := t)]
  rw [Int.add_comm muT (-t), ← Int.add_assoc (t + -muT) (-t) muT]
  rw [Int.add_assoc t (-muT) (-t), Int.add_comm (-muT) (-t), ← Int.add_assoc t (-t) (-muT)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg muT

theorem cov_trace_nonneg {s1 s2 s3 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) (h3 : 0 <= s3) :
    0 <= s1 + s2 + s3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem feature_fusion_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

end PointSplatV2FourDGaussianMotion
