namespace HypersurfaceCurvature

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have h1 := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at h1
      exact h1
    have hsq : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hsq]
    exact Int.mul_nonneg hn hn

theorem two_var_umbilic_identity (k1 k2 : Int) :
    2 * (k1 * k1 + k2 * k2) - (k1 + k2) * (k1 + k2) = (k1 - k2) * (k1 - k2) := by
  have hL : 2 * (k1 * k1 + k2 * k2) - (k1 + k2) * (k1 + k2) =
      (k1 * k1 + k2 * k2) + (-(k1 * k2) + -(k1 * k2)) +
      ((k1 * k1 + -(k1 * k1)) + (k2 * k2 + -(k2 * k2))) := by
    simp only [Int.sub_eq_add_neg, Int.two_mul, Int.add_mul, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  have hR : (k1 - k2) * (k1 - k2) =
      (k1 * k1 + k2 * k2) + (-(k1 * k2) + -(k1 * k2)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem two_var_cauchy_schwarz (k1 k2 : Int) :
    (k1 + k2) * (k1 + k2) <= 2 * (k1 * k1 + k2 * k2) := by
  apply Int.le_of_sub_nonneg
  rw [two_var_umbilic_identity k1 k2]
  exact sq_nonneg (k1 - k2)

theorem three_var_umbilic_identity (k1 k2 k3 : Int) :
    2 * (3 * (k1 * k1 + k2 * k2 + k3 * k3) - (k1 + k2 + k3) * (k1 + k2 + k3)) =
    ((k1 - k2) * (k1 - k2) + (k1 - k3) * (k1 - k3) + (k2 - k3) * (k2 - k3)) +
    ((k1 - k2) * (k1 - k2) + (k1 - k3) * (k1 - k3) + (k2 - k3) * (k2 - k3)) := by
  have h3 : ∀ x : Int, 3 * x = x + (x + x) := by
    intro x
    rw [show (3 : Int) = 1 + 2 by rfl, Int.add_mul, Int.one_mul, Int.two_mul]
  have hL : 2 * (3 * (k1 * k1 + k2 * k2 + k3 * k3) - (k1 + k2 + k3) * (k1 + k2 + k3)) =
      ((k1 * k1 + k1 * k1 + k1 * k1 + k1 * k1) +
       (k2 * k2 + k2 * k2 + k2 * k2 + k2 * k2) +
       (k3 * k3 + k3 * k3 + k3 * k3 + k3 * k3) +
       (-(k1 * k2) + -(k1 * k2) + -(k1 * k2) + -(k1 * k2) +
        -(k1 * k3) + -(k1 * k3) + -(k1 * k3) + -(k1 * k3) +
        -(k2 * k3) + -(k2 * k3) + -(k2 * k3) + -(k2 * k3))) +
      ((k1 * k1 + -(k1 * k1)) + (k1 * k1 + -(k1 * k1)) +
       (k2 * k2 + -(k2 * k2)) + (k2 * k2 + -(k2 * k2)) +
       (k3 * k3 + -(k3 * k3)) + (k3 * k3 + -(k3 * k3))) := by
    rw [h3]
    simp only [Int.sub_eq_add_neg, Int.two_mul, Int.add_mul, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  have hR : ((k1 - k2) * (k1 - k2) + (k1 - k3) * (k1 - k3) + (k2 - k3) * (k2 - k3)) +
      ((k1 - k2) * (k1 - k2) + (k1 - k3) * (k1 - k3) + (k2 - k3) * (k2 - k3)) =
      (k1 * k1 + k1 * k1 + k1 * k1 + k1 * k1) +
      (k2 * k2 + k2 * k2 + k2 * k2 + k2 * k2) +
      (k3 * k3 + k3 * k3 + k3 * k3 + k3 * k3) +
      (-(k1 * k2) + -(k1 * k2) + -(k1 * k2) + -(k1 * k2) +
       -(k1 * k3) + -(k1 * k3) + -(k1 * k3) + -(k1 * k3) +
       -(k2 * k3) + -(k2 * k3) + -(k2 * k3) + -(k2 * k3)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem scalar_curvature_trace_identity (sumH normA2 Rscaled : Int)
    (hR : Rscaled = sumH * sumH - normA2) :
    normA2 + Rscaled = sumH * sumH := by
  rw [hR]
  have hA : normA2 + (sumH * sumH - normA2) = sumH * sumH + (normA2 + -normA2) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hA, Int.add_right_neg, Int.add_zero]

theorem scalar_nonneg_iff_norm_bound (sumH normA2 : Int)
    (h : 0 <= sumH * sumH - normA2) :
    normA2 <= sumH * sumH :=
  Int.le_of_sub_nonneg h

theorem norm_bound_implies_scalar_nonneg (sumH normA2 : Int)
    (h : normA2 <= sumH * sumH) :
    0 <= sumH * sumH - normA2 :=
  Int.sub_nonneg_of_le h

theorem scalar_upper_via_umbilic (n sumH normA2 Rscaled : Int)
    (hR : Rscaled = sumH * sumH - normA2)
    (hU : sumH * sumH <= n * normA2) (hn : 0 <= n - 1) :
    Rscaled <= (n - 1) * normA2 := by
  have _guard := hn
  apply Int.le_of_sub_nonneg
  rw [hR]
  have hD : (n - 1) * normA2 - (sumH * sumH - normA2) =
      (n * normA2 - sumH * sumH) + (normA2 + -normA2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul]
    simp only [Int.neg_add, Int.neg_neg]
    rw [Int.neg_mul, Int.one_mul]
    ac_rfl
  rw [hD, Int.add_right_neg, Int.add_zero]
  exact Int.sub_nonneg_of_le hU

theorem dim_gap_identity (n : Int) :
    (n - 1) * (n - 1) - n * (n - 2) = 1 := by
  have h2r : n * 2 = n + n := by
    rw [Int.mul_comm, Int.two_mul]
  have hL : (n - 1) * (n - 1) - n * (n - 2) =
      1 + (n * n + -(n * n)) + (n + -n) + (n + -n) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.neg_add]
    rw [h2r]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem scalar_splitting_gap (n H R : Int)
    (hHR : H * H <= R) (hn1 : 0 <= n - 1) (hn2 : 0 <= n - 2) :
    n * (n - 2) * (H * H) <= (n - 1) * (n - 1) * R := by
  have h1 : n * (n - 2) * (H * H) <= n * (n - 2) * R := by
    apply Int.mul_le_mul_of_nonneg_left hHR
    apply Int.mul_nonneg
    · have h01 : (0 : Int) <= 1 := Int.natCast_nonneg 1
      have h0n : 0 <= (n - 1) + 1 := Int.add_nonneg hn1 h01
      have hsimp : (n - 1) + 1 = n := by
        simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
      rw [hsimp] at h0n
      exact h0n
    · exact hn2
  have h2 : n * (n - 2) * R <= (n - 1) * (n - 1) * R := by
    apply Int.mul_le_mul_of_nonneg_right
    · apply Int.le_of_sub_nonneg
      rw [dim_gap_identity n]
      exact Int.natCast_nonneg 1
    · exact Int.le_trans (sq_nonneg H) hHR
  exact Int.le_trans h1 h2

theorem newton_maclaurin_step (H1 H2 : Int) (hgap : 0 <= H1 * H1 - H2) :
    H2 <= H1 * H1 :=
  Int.le_of_sub_nonneg hgap

theorem positive_dilation_h1 (c k1 k2 : Int) :
    c * k1 + c * k2 = c * (k1 + k2) := by
  rw [Int.mul_add]

theorem positive_dilation_s2 (c k1 k2 : Int) :
    (c * k1) * (c * k2) = (c * c) * (k1 * k2) := by
  ac_rfl

theorem positive_dilation_norm2 (c k1 k2 : Int) :
    (c * k1) * (c * k1) + (c * k2) * (c * k2) = (c * c) * (k1 * k1 + k2 * k2) := by
  rw [Int.mul_add]
  have h1 : (c * k1) * (c * k1) = c * c * (k1 * k1) := by ac_rfl
  have h2 : (c * k2) * (c * k2) = c * c * (k2 * k2) := by ac_rfl
  rw [h1, h2]

theorem positive_dilation_umbilic_gap (c H1 H2 : Int) :
    (c * H1) * (c * H1) - (c * c) * H2 = (c * c) * (H1 * H1 - H2) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have h1 : (c * H1) * (c * H1) = c * c * (H1 * H1) := by ac_rfl
  rw [h1]

theorem scalar_curvature_three_sum (k1 k2 k3 : Int) :
    (k1 + k2 + k3) * (k1 + k2 + k3) - (k1 * k1 + k2 * k2 + k3 * k3) =
    2 * (k1 * k2 + k1 * k3 + k2 * k3) := by
  have hL : (k1 + k2 + k3) * (k1 + k2 + k3) - (k1 * k1 + k2 * k2 + k3 * k3) =
      ((k1 * k2 + k1 * k2) + (k1 * k3 + k1 * k3) + (k2 * k3 + k2 * k3)) +
      ((k1 * k1 + -(k1 * k1)) + (k2 * k2 + -(k2 * k2)) + (k3 * k3 + -(k3 * k3))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  have hR : 2 * (k1 * k2 + k1 * k3 + k2 * k3) =
      (k1 * k2 + k1 * k2) + (k1 * k3 + k1 * k3) + (k2 * k3 + k2 * k3) := by
    rw [Int.two_mul]
    ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem mean_shift_norm_identity (k1 k2 h : Int) :
    (k1 - h) * (k1 - h) + (k2 - h) * (k2 - h) =
    k1 * k1 + k2 * k2 - 2 * h * (k1 + k2) + 2 * h * h := by
  have hL : (k1 - h) * (k1 - h) + (k2 - h) * (k2 - h) =
      k1 * k1 + k2 * k2 + (-(h * k1) + -(h * k1)) + (-(h * k2) + -(h * k2)) + (h * h + h * h) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  have hR : k1 * k1 + k2 * k2 - 2 * h * (k1 + k2) + 2 * h * h =
      k1 * k1 + k2 * k2 + (-(h * k1) + -(h * k1)) + (-(h * k2) + -(h * k2)) + (h * h + h * h) := by
    simp only [Int.sub_eq_add_neg, Int.two_mul, Int.add_mul, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  rw [hL, hR]

theorem traceless_norm_nonneg (k1 k2 h : Int) :
    0 <= (k1 - h) * (k1 - h) + (k2 - h) * (k2 - h) :=
  Int.add_nonneg (sq_nonneg (k1 - h)) (sq_nonneg (k2 - h))

theorem harmonic_hypersurface_scalar_nonpos (normA2 Rscaled : Int)
    (hH : Rscaled = -normA2) (hA : 0 <= normA2) :
    Rscaled <= 0 := by
  rw [hH]
  have h1 := Int.add_le_add_right hA (-normA2)
  rw [Int.zero_add, Int.add_right_neg] at h1
  exact h1

theorem bounded_higher_curvature_monotone (c bound1 bound2 : Int)
    (hc : 0 <= c) (hb : bound1 <= bound2) :
    c * bound1 <= c * bound2 :=
  Int.mul_le_mul_of_nonneg_left hb hc

end HypersurfaceCurvature
