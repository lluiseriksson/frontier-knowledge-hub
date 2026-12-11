namespace MageAccidentalRulers

theorem support_extent_total_span (y : Int) :
    23 * y - (-3 * y) = 26 * y := by
  have h : 23 * y + 3 * y = (23 + 3) * y := (Int.add_mul 23 3 y).symm
  rw [Int.sub_eq_add_neg, Int.neg_mul, Int.neg_neg]
  exact h

theorem support_extent_midpoint_sum (y : Int) :
    (-3 * y) + (23 * y) = 2 * (10 * y) := by
  have h1 : (-3 * y) + (23 * y) = ((-3) + 23) * y := (Int.add_mul (-3) 23 y).symm
  have h2 : (-3 : Int) + 23 = 20 := rfl
  have h3 : (20 : Int) * y = 2 * (10 * y) := by
    have h20 : (20 : Int) = 2 * 10 := rfl
    rw [h20, Int.mul_assoc]
  rw [h1, h2, h3]

theorem support_lower_margin_nonpos (y : Int) (hy : 0 <= y) :
    -3 * y <= 0 := by
  have h0 : 0 <= 3 * y := Int.mul_nonneg (by decide) hy
  have hn : -(3 * y) <= 0 := Int.neg_nonpos_of_nonneg h0
  rw [Int.neg_mul]
  exact hn

theorem support_upper_exceeds_object (y : Int) (hy : 0 <= y) :
    20 * y <= 23 * y := by
  have h : 23 * y = 20 * y + 3 * y := by
    have h23 : (23 : Int) = 20 + 3 := rfl
    rw [h23, Int.add_mul]
  have h3 : 0 <= 3 * y := Int.mul_nonneg (by decide) hy
  rw [h]
  exact Int.le_add_of_nonneg_right h3

theorem scale_posterior_log_add (lp0 lq1 lq2 : Int) :
    lp0 + (lq1 + lq2) = (lp0 + lq1) + lq2 :=
  (Int.add_assoc lp0 lq1 lq2).symm

theorem residual_sum_vanishes_three (x1 x2 x3 mu : Int)
    (hmu : 3 * mu = x1 + x2 + x3) :
    (x1 - mu) + (x2 - mu) + (x3 - mu) = 0 := by
  have har : (x1 - mu) + (x2 - mu) + (x3 - mu) =
      (x1 + x2 + x3) - 3 * mu := by
    repeat rw [Int.sub_eq_add_neg]
    have h3 : 3 * mu = mu + mu + mu := by
      have h3e : (3 : Int) = 1 + 1 + 1 := rfl
      rw [h3e, Int.add_mul, Int.add_mul, Int.one_mul]
    rw [h3, Int.neg_add, Int.neg_add]
    ac_rfl
  rw [har, hmu, Int.sub_self]

theorem student_t_dof_pos (m : Int) (hm : 2 <= m) :
    1 <= m - 1 := by
  have h1 : (2 : Int) - 1 = 1 := rfl
  have hle : (2 : Int) - 1 <= m - 1 := Int.sub_le_sub_right hm 1
  rw [h1] at hle
  exact hle

theorem student_t_variance_sum_identity (x1 x2 mu : Int)
    (hmu : 2 * mu = x1 + x2) :
    (x1 - mu) * (x1 - mu) + (x2 - mu) * (x2 - mu) =
      x1 * x1 + x2 * x2 - 2 * mu * mu := by
  have hsq : ∀ a b : Int, (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
    intro a b
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h2 : a * b + b * a = 2 * (a * b) := by
      rw [Int.mul_comm b a, ← Int.two_mul (a * b)]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have hneg : -(a * b) + -(b * a) = -(2 * (a * b)) := by
      rw [← Int.neg_add, h2]
    have ha : (a * a + -(a * b)) + (-(b * a) + b * b) =
        a * a + (-(a * b) + -(b * a)) + b * b := by ac_rfl
    rw [ha, hneg]
  rw [hsq x1 mu, hsq x2 mu]
  have hlin : -(2 * (x1 * mu)) + -(2 * (x2 * mu)) = -(4 * (mu * mu)) := by
    have hd : 2 * (x1 * mu) + 2 * (x2 * mu) = 2 * ((x1 + x2) * mu) := by
      rw [← Int.mul_add, ← Int.add_mul]
    rw [← Int.neg_add, hd, ← hmu]
    have h4 : 2 * (2 * mu * mu) = 4 * (mu * mu) := by
      have hm : 2 * (2 * mu * mu) = (2 * 2) * (mu * mu) := by ac_rfl
      have h22 : (2 : Int) * 2 = 4 := rfl
      rw [hm, h22]
    rw [h4]
  repeat rw [Int.sub_eq_add_neg]
  have hcomb : (x1 * x1 + -(2 * (x1 * mu)) + mu * mu) +
      (x2 * x2 + -(2 * (x2 * mu)) + mu * mu) =
      (x1 * x1 + x2 * x2) + (-(2 * (x1 * mu)) + -(2 * (x2 * mu))) + (mu * mu + mu * mu) := by ac_rfl
  rw [hcomb, hlin]
  have h2mu : mu * mu + mu * mu = 2 * (mu * mu) := (Int.two_mul (mu * mu)).symm
  have h42 : -(4 * (mu * mu)) + 2 * (mu * mu) = -(2 * (mu * mu)) := by
    have h4 : (4 : Int) = 2 + 2 := rfl
    rw [h4, Int.add_mul, Int.neg_add]
    have z : -(2 * (mu * mu)) + 2 * (mu * mu) = 0 := by
      rw [Int.add_comm (-(2 * (mu * mu))), ← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.add_assoc, z, Int.add_zero]
  have hf : (x1 * x1 + x2 * x2) + -(4 * (mu * mu)) + (mu * mu + mu * mu) =
      (x1 * x1 + x2 * x2) + (-(4 * (mu * mu)) + 2 * (mu * mu)) := by
    rw [h2mu, Int.add_assoc]
  have hmul : 2 * mu * mu = 2 * (mu * mu) := Int.mul_assoc 2 mu mu
  rw [hf, h42, hmul]

theorem sample_scale_factor_pos (m : Int) (hm : 2 <= m) :
    0 < m * (m - 1) := by
  have hm0 : 0 < m := Int.lt_of_lt_of_le (by decide) hm
  have hm1 : 0 < m - 1 := Int.lt_of_lt_of_le (by decide) (student_t_dof_pos m hm)
  exact Int.mul_pos hm0 hm1

theorem robust_weight_convex_swap (wmin e : Int) :
    wmin + (1 - wmin) * e = e + (1 - e) * wmin := by
  rw [Int.sub_mul, Int.sub_mul, Int.one_mul, Int.one_mul]
  have hc : wmin * e = e * wmin := Int.mul_comm wmin e
  repeat rw [Int.sub_eq_add_neg]
  rw [hc]
  ac_rfl

theorem robust_weight_ge_wmin (wmin e : Int) (hw : wmin <= 1) (he : 0 <= e) :
    wmin <= wmin + (1 - wmin) * e := by
  have h1w : 0 <= 1 - wmin := Int.sub_nonneg.mpr hw
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg h1w he)

theorem robust_weight_le_one (wmin e : Int) (hw : wmin <= 1) (he : e <= 1) :
    wmin + (1 - wmin) * e <= 1 := by
  have h1w : 0 <= 1 - wmin := Int.sub_nonneg.mpr hw
  have h1e : 0 <= 1 - e := Int.sub_nonneg.mpr he
  have hdiff : 1 - (wmin + (1 - wmin) * e) = (1 - wmin) * (1 - e) := by
    rw [Int.mul_sub, Int.mul_one]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add]
    ac_rfl
  exact Int.sub_nonneg.mp (by rw [hdiff]; exact Int.mul_nonneg h1w h1e)

theorem absrel_reduction_strict (eold : Int) (he : 0 < eold) :
    379 * eold < 500 * eold := by
  have hsub : 500 * eold - 379 * eold = 121 * eold := by
    rw [← Int.sub_mul]
    have h121 : (500 : Int) - 379 = 121 := rfl
    rw [h121]
  exact Int.sub_pos.mp (by rw [hsub]; exact Int.mul_pos (by decide) he)

theorem frame_clip_ratio_23 : (2300000 : Nat) = 23 * 100000 := rfl

theorem depth_scale_pos_preserved (s rel : Int) (hs : 0 < s) (hr : 0 < rel) :
    0 < s * rel :=
  Int.mul_pos hs hr

theorem metric_error_zero_exact (d : Int) : d - d = 0 := Int.sub_self d

theorem loss_sum_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) : 0 <= a + b :=
  Int.add_nonneg ha hb

theorem relative_rank_order_preserved (s d1 d2 : Int) (hs : 0 < s) (hd : d1 < d2) :
    s * d1 < s * d2 := by
  have hsub : s * d2 - s * d1 = s * (d2 - d1) := (Int.mul_sub s d2 d1).symm
  exact Int.sub_pos.mp (by rw [hsub]; exact Int.mul_pos hs (Int.sub_pos.mpr hd))

theorem multi_ruler_agreement_nonneg (w1 w2 r1 r2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    0 <= w1 * (r1 * r1) + w2 * (r2 * r2) := by
  have sq : ∀ x : Int, 0 <= x * x := fun x =>
    match Int.le_total 0 x with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.add_nonneg (Int.mul_nonneg hw1 (sq r1)) (Int.mul_nonneg hw2 (sq r2))

theorem benchmark_absrel_transitivity (e_mage e_b1 e_b2 : Int)
    (h1 : e_mage < e_b1) (h2 : e_b1 < e_b2) : e_mage < e_b2 :=
  Int.lt_trans h1 h2

end MageAccidentalRulers
