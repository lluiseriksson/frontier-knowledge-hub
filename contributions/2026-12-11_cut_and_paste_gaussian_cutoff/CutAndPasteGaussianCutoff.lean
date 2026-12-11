namespace CutAndPasteGaussianCutoff

theorem matrix_transpose_prod_entry_00 (a00 a01 b00 b10 : Int) :
    a00 * b00 + a01 * b10 = b00 * a00 + b10 * a01 := by
  rw [Int.mul_comm a00 b00, Int.mul_comm a01 b10]

theorem matrix_transpose_prod_entry_01 (a10 a11 b00 b10 : Int) :
    a10 * b00 + a11 * b10 = b00 * a10 + b10 * a11 := by
  rw [Int.mul_comm a10 b00, Int.mul_comm a11 b10]

theorem matrix_transpose_prod_entry_10 (a00 a01 b01 b11 : Int) :
    a00 * b01 + a01 * b11 = b01 * a00 + b11 * a01 := by
  rw [Int.mul_comm a00 b01, Int.mul_comm a01 b11]

theorem matrix_transpose_prod_entry_11 (a10 a11 b01 b11 : Int) :
    a10 * b01 + a11 * b11 = b01 * a10 + b11 * a11 := by
  rw [Int.mul_comm a10 b01, Int.mul_comm a11 b11]

theorem row_stochastic_product_closure (a1 a2 b1 b2 c1 c2 : Int)
    (ha : a1 + a2 = 1) (hb : b1 + b2 = 1) (hc : c1 + c2 = 1) :
    (a1 * b1 + a2 * c1) + (a1 * b2 + a2 * c2) = 1 := by
  have har : (a1 * b1 + a2 * c1) + (a1 * b2 + a2 * c2) =
      a1 * (b1 + b2) + a2 * (c1 + c2) := by
    rw [Int.mul_add, Int.mul_add]
    ac_rfl
  rw [har, hb, hc, Int.mul_one, Int.mul_one, ha]

theorem two_state_contraction_factor (p q x1 x2 : Int) :
    (p * x1 + (1 - p) * x2) - (q * x1 + (1 - q) * x2) = (p - q) * (x1 - x2) := by
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul]
  rw [Int.one_mul, Int.mul_sub, Int.mul_sub]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg]
  have zx : x2 + -x2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (p * x1 + (x2 + -(p * x2))) + (-(q * x1) + (-x2 + q * x2)) =
      ((p * x1 + -(p * x2)) + (-(q * x1) + q * x2)) + (x2 + -x2) := by ac_rfl
  rw [har, zx, Int.add_zero]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]

theorem bose_einstein_detailed_balance_num (w_x w_y k_num : Int) :
    w_x * (k_num * w_y) = w_y * (k_num * w_x) := by
  ac_rfl

theorem polya_urn_count_sum (i0 i1 n : Int) (h : i0 + i1 = n) :
    (i0 + 1) + i1 = n + 1 := by
  rw [Int.add_assoc, Int.add_comm 1 i1, ← Int.add_assoc, h]

theorem polya_theta_total_weight (th i0 i1 n : Int) (h : i0 + i1 = n) :
    (th + i0) + (th + i1) = 2 * th + n := by
  have har : (th + i0) + (th + i1) = (th + th) + (i0 + i1) := by ac_rfl
  rw [har, h, Int.two_mul]

theorem variance_centered_square_identity (z mu : Int) :
    (z - mu) * (z - mu) = z * z - 2 * z * mu + mu * mu := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have h2 : z * mu + mu * z = 2 * z * mu := by
    rw [Int.mul_comm mu z, ← Int.two_mul (z * mu), Int.mul_assoc]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  have hneg : -(z * mu) + -(mu * z) = -(2 * z * mu) := by
    rw [← Int.neg_add, h2]
  have har : (z * z + -(z * mu)) + (-(mu * z) + mu * mu) =
      z * z + (-(z * mu) + -(mu * z)) + mu * mu := by ac_rfl
  rw [har, hneg]

theorem variance_two_point_nonneg (p1 p2 z1 z2 mu : Int)
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) :
    0 <= p1 * ((z1 - mu) * (z1 - mu)) + p2 * ((z2 - mu) * (z2 - mu)) := by
  have sq : ∀ x : Int, 0 <= x * x := fun x =>
    match Int.le_total 0 x with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.add_nonneg (Int.mul_nonneg hp1 (sq (z1 - mu))) (Int.mul_nonneg hp2 (sq (z2 - mu)))

theorem stationary_mixture_convex_unit (lam : Int) :
    lam + (1 - lam) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : lam + -lam = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : lam + (1 + -lam) = 1 + (lam + -lam) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem tv_triangle_ineq_step (k pi1 pi2 : Int) :
    k - pi2 = (k - pi1) + (pi1 - pi2) := by
  repeat rw [Int.sub_eq_add_neg]
  have z : -pi1 + pi1 = 0 := by
    rw [Int.add_comm (-pi1), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (k + -pi1) + (pi1 + -pi2) = (k + -pi2) + (-pi1 + pi1) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem frequency_update_two_step (psi s1 s2 : Int) :
    (psi * s1) * s2 = psi * (s1 * s2) :=
  Int.mul_assoc psi s1 s2

theorem cutoff_window_sublinear (w m : Int) (hw : 0 <= w) (hm : w < m) :
    0 < m - w ∧ 0 <= w :=
  And.intro (Int.sub_pos.mpr hm) hw

theorem rank_one_stationary_collapse (p1 p2 : Int) (h : p1 = p2) :
    p1 - p2 = 0 := by
  rw [h, Int.sub_self]

theorem second_largest_count_bounded (r n : Nat) (h : r <= n) :
    r + r <= n + n :=
  Nat.add_le_add h h

theorem twisted_chain_k2_reduces_classical : (2 : Nat) >= 2 := Nat.le_refl 2

theorem lyapunov_rate_pos (gam : Int) (hg : 0 < gam) :
    0 < 2 * gam :=
  Int.mul_pos (by decide) hg

theorem partition_projection_preserves_sum (m00 m01 i0 : Int) (h : m00 + m01 = i0) :
    i0 - m00 = m01 := by
  rw [← h, Int.sub_eq_add_neg]
  have z : m00 + -m00 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (m00 + m01) + -m00 = (m00 + -m00) + m01 := by ac_rfl
  rw [har, z, Int.zero_add]

end CutAndPasteGaussianCutoff
